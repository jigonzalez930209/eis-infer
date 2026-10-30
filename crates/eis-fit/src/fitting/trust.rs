//! The trust region of the Levenberg-Marquardt step.
//!
//! Two bounds apply to the step the optimizer takes in the unbounded
//! coordinates:
//!
//! - the **trust region** caps the norm of the step, so a nearly singular
//!   direction cannot throw the iterate across the parameter space. The
//!   radius is relative to the iterate — it grows with the point — so it
//!   truncates the steps that are large *compared with where the optimizer
//!   already is*, and it shrinks when a step is rejected, so the next
//!   attempt stays closer to the linearization;
//! - the **saturation cap** keeps every coordinate inside `|u| ≤ 20`,
//!   where the logistic transform is still numerically differentiable. A
//!   step that would cross it saturates the coordinate, and a saturated
//!   coordinate can no longer move (`docs/DATA.md`).

/// Logistic-saturation threshold in `u` space: beyond it the transform is
/// numerically flat (`dp/du ≈ 0`) and the coordinate cannot move.
pub(super) const SATURATION_U: f64 = 20.0;

/// Factor of the trust radius: the radius is this factor times `1 + ||u||`.
pub(super) const TRUST_RADIUS_FACTOR: f64 = 1.0;

/// Factor the trust radius shrinks by when a step is rejected.
pub(super) const TRUST_SHRINK: f64 = 0.5;

/// Smallest trust radius in the unbounded coordinates.
pub(super) const TRUST_RADIUS_MIN: f64 = 1e-8;

/// The Euclidean norm of a vector.
pub(super) fn norm(vector: &[f64]) -> f64 {
    vector.iter().map(|v| v * v).sum::<f64>().sqrt()
}

/// The trust radius at the point `u`.
///
/// The radius scales with the iterate: a step that is large compared with
/// the current point is the only one the region truncates, so a far-away
/// start is not blocked by a fixed radius.
pub(super) fn trust_radius(u: &[f64]) -> f64 {
    TRUST_RADIUS_FACTOR * (1.0 + norm(u))
}

/// Keeps the step inside the trust region and out of the saturation
/// plateau.
///
/// Returns `true` when the step was modified.
pub(super) fn bound_step(u: &[f64], step: &mut [f64], radius: f64) -> bool {
    let mut bounded = false;
    let norm = norm(step);
    if norm > radius && norm > 0.0 {
        let scale = radius / norm;
        for value in step.iter_mut() {
            *value *= scale;
        }
        bounded = true;
    }
    for (index, value) in step.iter_mut().enumerate() {
        // A coordinate already at the saturation plateau is immobile: its
        // step is zero by the optimizer's own rule, and the cap must not
        // drag it back *onto* the plateau — there the test for saturation
        // would stop firing and the coordinate would become free again.
        if u[index].abs() >= SATURATION_U {
            continue;
        }
        let target = u[index] + *value;
        if target.abs() > SATURATION_U {
            *value = SATURATION_U.copysign(target) - u[index];
            bounded = true;
        }
    }
    bounded
}
