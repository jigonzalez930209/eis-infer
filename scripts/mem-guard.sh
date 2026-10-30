#!/usr/bin/env bash
# Memory and disk guard for heavy commands (cargo builds/tests, benchmarks).
#
# Why this exists
# ---------------
# The workstation has 14 GiB of RAM and runs the desktop session plus
# `systemd-oomd`. A parallel cargo build/link can push the user slice over the
# memory-pressure limit and systemd-oomd then kills the desktop application
# scope (Cursor/OpenCode), not the build. This wrapper:
#
# 1. waits until enough memory and disk are available (preflight),
# 2. re-executes the command inside a user systemd scope with a `MemoryHigh`
# soft throttle and a hard `MemoryMax` cap, so the kernel kills that
# scope only if the cap is exceeded (never the desktop),
# 3. watches `MemAvailable` and stops the command if it drops below a floor
# (defense in depth when the limit cannot be enforced),
# 4. reports the peak memory of the scope.
#
# Usage
# -----
# scripts/mem-guard.sh cargo test --workspace -j 4
# scripts/mem-guard.sh cargo run --release -p eis-pipeline --example production
#
# Environment overrides
# ---------------------
# EIS_MEM_GUARD_MAX_MB cgroup hard cap in MiB (default 10240)
# EIS_MEM_GUARD_HIGH_MB cgroup soft throttle in MiB (default 8192)
# EIS_MEM_GUARD_SWAP_MB cgroup swap cap in MiB (default 2048)
# EIS_MEM_GUARD_FLOOR_MB Watchdog floor in MiB (default 1536)
# EIS_MEM_GUARD_REQUIRED_MB Preflight minimum in MiB (default 2048)
# EIS_MEM_GUARD_MIN_FREE_DISK_MB Preflight disk floor in MiB (default 3072)
# EIS_MEM_GUARD_JOB_MB Memory budget per cargo job (default 2000)
# EIS_MEM_GUARD_RESERVE_MB RAM reserved for the desktop (default 3500)
# EIS_MEM_GUARD_MAX_JOBS Upper bound on adaptive cargo jobs (default 8)
# EIS_MEM_GUARD_INNER=1 Internal; marks the inner invocation.
#
# CPU and GPU are never throttled: the only resource bounded here is memory.
# For cargo commands the guard computes `CARGO_BUILD_JOBS` from the available
# memory (jobs are RAM-bound, not CPU-bound), so the build uses as many cores
# as fit in the cap; runtime stages (Rayon benchmarks, GPU suites) keep every
# core and the GPU.

set -euo pipefail

# Workstation LibTorch environment for the Burn `tch` backend (CUDA). When the
# file exists, every heavy command run through this guard gets LIBTORCH and
# LD_LIBRARY_PATH without requiring a login shell.
if [[ -f "${HOME}/.config/eis-libtorch.env" ]]; then
 # shellcheck disable=SC1091
 source "${HOME}/.config/eis-libtorch.env"
fi

# Exported so the re-executed inner invocation inside the systemd scope sees
# the same limits.
export EIS_MEM_GUARD_MAX_MB=${EIS_MEM_GUARD_MAX_MB:-10240}
export EIS_MEM_GUARD_HIGH_MB=${EIS_MEM_GUARD_HIGH_MB:-8192}
export EIS_MEM_GUARD_SWAP_MB=${EIS_MEM_GUARD_SWAP_MB:-2048}
export EIS_MEM_GUARD_FLOOR_MB=${EIS_MEM_GUARD_FLOOR_MB:-1536}
export EIS_MEM_GUARD_REQUIRED_MB=${EIS_MEM_GUARD_REQUIRED_MB:-2048}
export EIS_MEM_GUARD_MIN_FREE_DISK_MB=${EIS_MEM_GUARD_MIN_FREE_DISK_MB:-3072}
export EIS_MEM_GUARD_JOB_MB=${EIS_MEM_GUARD_JOB_MB:-2000}
export EIS_MEM_GUARD_RESERVE_MB=${EIS_MEM_GUARD_RESERVE_MB:-3500}
export EIS_MEM_GUARD_MAX_JOBS=${EIS_MEM_GUARD_MAX_JOBS:-8}

MAX_MB=${EIS_MEM_GUARD_MAX_MB}
HIGH_MB=${EIS_MEM_GUARD_HIGH_MB}
SWAP_MB=${EIS_MEM_GUARD_SWAP_MB}
FLOOR_MB=${EIS_MEM_GUARD_FLOOR_MB}
REQUIRED_MB=${EIS_MEM_GUARD_REQUIRED_MB}
DISK_MB=${EIS_MEM_GUARD_MIN_FREE_DISK_MB}
JOB_MB=${EIS_MEM_GUARD_JOB_MB}
RESERVE_MB=${EIS_MEM_GUARD_RESERVE_MB}
MAX_JOBS=${EIS_MEM_GUARD_MAX_JOBS}

available_mb() { awk '/^MemAvailable:/{print int($2/1024)}' /proc/meminfo; }
disk_free_mb() { df -Pm "$PWD" | awk 'NR==2{print $4}'; }

if (( $# == 0 )); then
 echo "usage: $0 <command> [args...]" >&2
 exit 64
fi

# Preflight: do not even start when the machine (or the disk) is already
# exhausted; wait briefly for reclaimable memory to come back.
waited=0
while (( $(available_mb) < REQUIRED_MB )); do
 if (( waited >= 60 )); then
 echo "[mem-guard] only $(available_mb) MiB available (< ${REQUIRED_MB} MiB); aborting" >&2
 exit 3
 fi
 sleep 2
 waited=$((waited + 2))
done
free_disk=$(disk_free_mb)
if (( free_disk < DISK_MB )); then
 echo "[mem-guard] only ${free_disk} MiB free on $(df -Pm "$PWD" | awk 'NR==2{print $6}') (< ${DISK_MB} MiB); aborting" >&2
 echo "[mem-guard] prune build artifacts (e.g. rm -rf target/debug/incremental) and retry" >&2
 exit 4
fi

# Cargo jobs are memory-bound, not CPU-bound: size the parallelism to the
# current headroom so the build uses every core that fits in RAM. An explicit
# CARGO_BUILD_JOBS (or a `-j` on the command line) always wins.
if [[ "$(basename -- "${1:-}")" == "cargo" && -z "${CARGO_BUILD_JOBS:-}" ]]; then
 headroom=$(( $(available_mb) - RESERVE_MB ))
 jobs=$(( headroom / JOB_MB ))
 if (( jobs < 2 )); then jobs=2; fi
 if (( jobs > MAX_JOBS )); then jobs=$MAX_JOBS; fi
 export CARGO_BUILD_JOBS=$jobs
 echo "[mem-guard] cargo jobs: ${jobs} (${JOB_MB} MiB/job, ${headroom} MiB headroom)" >&2
fi

# Outer invocation: cap the whole command in a user systemd scope so a runaway
# build is killed by its own cgroup limit instead of pressuring the session.
if [[ -z "${EIS_MEM_GUARD_INNER:-}" ]] && command -v systemd-run >/dev/null 2>&1; then
 if systemd-run --user --scope -q true >/dev/null 2>&1; then
 export EIS_MEM_GUARD_INNER=1
 self=$(readlink -f "$0")
 exec systemd-run --user --scope -q --unit="eis-mem-guard-$$" \
 -p MemoryMax="${MAX_MB}M" -p MemoryHigh="${HIGH_MB}M" \
 -p MemorySwapMax="${SWAP_MB}M" \
 -- "$self" "$@"
 fi
 echo "[mem-guard] user systemd scope unavailable; running with the watchdog only" >&2
fi

# Inner invocation: run the command in its own process group and watch
# MemAvailable so the build stops before the kernel targets the desktop.
set -m
"$@" &
child=$!

floor=${FLOOR_MB}
(
 while kill -0 "$child" 2>/dev/null; do
 if (( $(available_mb) < floor )); then
 echo "[mem-guard] MemAvailable below ${floor} MiB: stopping the command" >&2
 kill -TERM -- "-$child" 2>/dev/null || kill -TERM "$child" 2>/dev/null || true
 sleep 5
 kill -KILL -- "-$child" 2>/dev/null || kill -KILL "$child" 2>/dev/null || true
 exit 0
 fi
 sleep 1
 done
) &
watcher=$!

status=0
wait "$child" || status=$?
kill "$watcher" 2>/dev/null || true
wait "$watcher" 2>/dev/null || true

# Best-effort peak-memory report of the capped scope.
cgroup=$(awk -F: '$1 == "0" {print $3}' /proc/self/cgroup 2>/dev/null || true)
if [[ -n "$cgroup" && -r "/sys/fs/cgroup${cgroup}/memory.peak" ]]; then
 peak=$(cat "/sys/fs/cgroup${cgroup}/memory.peak" 2>/dev/null || echo 0)
 echo "[mem-guard] peak scope memory: $((peak / 1024 / 1024)) MiB (cap ${MAX_MB} MiB)" >&2
fi

exit "$status"
