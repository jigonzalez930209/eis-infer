#!/usr/bin/env bash
# Runs a campaign queue (run_queues.sh / run_queues_quick.sh) under guards so a
# long run cannot take the workstation down. The queue itself is unchanged: same
# scripts, same flags, same --workers, so the results are the same; only the
# resources it may use are bounded.
#
# Why this exists
# ---------------
# The 2026-11-02 session froze the machine (hard hang, no kernel error in the
# journal) while the replay queue ran with all 12 threads busy for hours on a
# laptop (i5-10500H). The memory cap in mem-guard.sh was not the limit that was
# hit: that run peaked at 247 MiB. So this wrapper bounds CPU and temperature as
# well as memory.
#
# Layers
# ------
# 1. The whole queue runs in a user systemd scope with:
#      MemoryMax / MemoryHigh / MemorySwapMax  (memory)
#      CPUQuota                                 (threads kept free for the desktop)
#      Nice / IOWeight                          (desktop wins contention)
#    Inside the scope EIS_MEM_GUARD_INNER=1 is set, so the per-step
#    scripts/mem-guard.sh does not create a second, uncapped scope; it still runs
#    its MemAvailable watchdog.
# 2. This script stays OUTSIDE the scope and watches, every second:
#      - MemAvailable below EIS_GUARD_FLOOR_MB,
#      - memory pressure (PSI "full" avg10) above EIS_GUARD_PSI_MAX,
#      - package temperature (x86_pkg_temp) at or above EIS_GUARD_TEMP_MAX,
#      - free disk on the log directory's filesystem (the mirror) below
#        EIS_GUARD_DISK_FLOOR_MB, so a full disk never truncates reports.
#    On a violation it kills the scope by unit name (every process in it, incl.
#    the eis binaries), logs why, and exits 3. Nothing else is touched.
# 3. A heartbeat line every EIS_GUARD_HEARTBEAT_S seconds goes to
#    logs/guard.log (temperature, memory, pressure, load), so the state before
#    any future freeze is on disk.
#
# Usage
# -----
#   scripts/campaigns_v03/guarded_queue.sh scripts/campaigns_v03/run_queues_quick.sh <mirror> <v0.2 archive>
#   nohup scripts/campaigns_v03/guarded_queue.sh ... > /dev/null 2>&1 &   # detached
#
# Environment overrides
# ---------------------
#   EIS_GUARD_MAX_MB        scope hard memory cap in MiB        (default 80 % of RAM)
#   EIS_GUARD_HIGH_MB       scope memory soft throttle in MiB   (default cap - 512)
#   EIS_GUARD_SWAP_MB       scope swap cap in MiB               (default 2048)
#   EIS_GUARD_CPU_PCT       scope CPU quota, 100 = one thread   (default 80 % of threads)
#   EIS_GUARD_FLOOR_MB      stop when MemAvailable is below     (default 2048)
#   EIS_GUARD_PSI_MAX       stop when memory PSI full avg10 > N (default 25)
#   EIS_GUARD_TEMP_MAX      stop at package temp >= N degC      (default 95)
#   EIS_GUARD_DISK_FLOOR_MB stop when free disk is below        (default 4096)
#   EIS_GUARD_HEARTBEAT_S   heartbeat period in seconds         (default 60)
#
# By default the queue may use 80 % of the RAM and 80 % of the hardware threads
# (on this 14 GiB / 12-thread laptop: ~11 GiB and 960 % CPU). The temperature
# stop (EIS_GUARD_TEMP_MAX, 95 C) and the MemAvailable floor still apply.

set -uo pipefail

if (( $# < 2 )); then
  echo "usage: $0 <queue script> <args...>   (e.g. run_queues_quick.sh <mirror> <archive>)" >&2
  exit 64
fi

# Defaults: 80 % of the machine's RAM and 80 % of its hardware threads.
TOTAL_MB=$(awk '/^MemTotal:/{print int($2/1024)}' /proc/meminfo)
THREADS=$(nproc)
MAX_MB=${EIS_GUARD_MAX_MB:-$(( TOTAL_MB * 80 / 100 ))}
# Soft throttle 512 MiB below the hard cap, so the kernel reclaims before the kill.
HIGH_MB=${EIS_GUARD_HIGH_MB:-$(( MAX_MB - 512 ))}
SWAP_MB=${EIS_GUARD_SWAP_MB:-2048}
CPU_PCT=${EIS_GUARD_CPU_PCT:-$(( THREADS * 80 ))}
FLOOR_MB=${EIS_GUARD_FLOOR_MB:-2048}
PSI_MAX=${EIS_GUARD_PSI_MAX:-25}
TEMP_MAX=${EIS_GUARD_TEMP_MAX:-95}
DISK_FLOOR_MB=${EIS_GUARD_DISK_FLOOR_MB:-4096}
HEARTBEAT_S=${EIS_GUARD_HEARTBEAT_S:-60}

QUEUE=$1; shift
[[ -f "$QUEUE" ]] || { echo "[guard] no such queue script: $QUEUE" >&2; exit 66; }
QUEUE_ABS=$(readlink -f "$QUEUE")
# The queues take the mirror as first argument and keep logs/ there.
if [[ -n "${EIS_GUARD_LOGDIR:-}" ]]; then
  LOGDIR=$EIS_GUARD_LOGDIR
elif [[ -d "${1:-}" ]]; then
  LOGDIR="$(readlink -f "$1")/logs"
else
  LOGDIR=$PWD/logs
fi
mkdir -p "$LOGDIR"
LOG="$LOGDIR/guard.log"

UNIT="eis-queue-guard-$$"
stamp() { date -u +%FT%TZ; }
log()   { echo "$(stamp) $*" | tee -a "$LOG" >&2; }

if ! systemd-run --user --scope -q true >/dev/null 2>&1; then
  log "[guard] refusing to run: no user systemd scope available (cannot enforce caps)"
  exit 69
fi

# Thermal zone of the CPU package (x86_pkg_temp); empty if not found.
pkg_temp_c() {
  local z
  for z in /sys/class/thermal/thermal_zone*; do
    if [[ "$(cat "$z/type" 2>/dev/null)" == x86_pkg_temp ]]; then
      echo $(( $(cat "$z/temp" 2>/dev/null || echo 0) / 1000 ))
      return
    fi
  done
}
available_mb() { awk '/^MemAvailable:/{print int($2/1024)}' /proc/meminfo; }
disk_free_mb() { df -Pm "$LOGDIR" | awk 'NR==2{print $4}'; }
psi_full_avg10() { awk '/^full/{split($2,a,"="); printf "%d", a[2]}' /proc/pressure/memory 2>/dev/null || echo 0; }

log "== start unit=$UNIT queue=$QUEUE_ABS args=$* cap=${MAX_MB}M high=${HIGH_MB}M cpu=${CPU_PCT}% temp<${TEMP_MAX}C floor=${FLOOR_MB}M psi<=${PSI_MAX} disk>=${DISK_FLOOR_MB}M"

# Launch the queue inside the capped scope, in the background so this script can
# keep watching. The scope is the only thing the kill below has to reach.
systemd-run --user --scope -q --unit="$UNIT" \
  -p MemoryMax="${MAX_MB}M" -p MemoryHigh="${HIGH_MB}M" -p MemorySwapMax="${SWAP_MB}M" \
  -p CPUQuota="${CPU_PCT}%" -p IOWeight=50 \
  -- env EIS_MEM_GUARD_INNER=1 nice -n 10 bash "$QUEUE_ABS" "$@" &
launcher=$!

stop_reason=""
last_beat=0
while kill -0 "$launcher" 2>/dev/null; do
  avail=$(available_mb)
  psi=$(psi_full_avg10)
  temp=$(pkg_temp_c)
  disk=$(disk_free_mb)
  now=$(date +%s)

  if (( now - last_beat >= HEARTBEAT_S )); then
    log "[heartbeat] temp=${temp:-n/a}C mem_avail=${avail}M psi_full10=${psi} disk_free=${disk}M load=$(cut -d' ' -f1-3 /proc/loadavg)"
    last_beat=$now
  fi

  if (( avail < FLOOR_MB )); then
    stop_reason="MemAvailable ${avail} MiB below ${FLOOR_MB} MiB"
  elif (( psi > PSI_MAX )); then
    stop_reason="memory PSI full avg10=${psi} above ${PSI_MAX}"
  elif [[ -n "$temp" ]] && (( temp >= TEMP_MAX )); then
    stop_reason="package temperature ${temp}C at or above ${TEMP_MAX}C"
  elif (( disk < DISK_FLOOR_MB )); then
    stop_reason="free disk ${disk} MiB below ${DISK_FLOOR_MB} MiB"
  fi

  if [[ -n "$stop_reason" ]]; then
    log "[guard] STOP: $stop_reason; killing scope $UNIT"
    systemctl --user kill -s TERM "$UNIT.scope" 2>/dev/null || true
    sleep 5
    systemctl --user kill -s KILL "$UNIT.scope" 2>/dev/null || true
    break
  fi
  sleep 1
done

wait "$launcher" 2>/dev/null
status=$?
if [[ -n "$stop_reason" ]]; then
  echo "== $(stamp) guard stopped the queue: $stop_reason" >> "$LOGDIR/queues.log" 2>/dev/null || true
  exit 3
fi
log "== end unit=$UNIT status=$status"
exit "$status"
