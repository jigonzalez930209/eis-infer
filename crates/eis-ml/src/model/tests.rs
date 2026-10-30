//! Tests of `Model::validate` that need the private entry point.

use super::*;
use crate::dataset::Dataset;
use crate::taxonomy::Taxonomy;
use crate::train::Train;

fn trained_model() -> Model {
    // `per_class` must cover train residues (`group % 10` outside 0/1), so 12
    // gives a non-empty train, validation and test split.
    let dataset = Dataset::generate(&Taxonomy::default(), 12, 8, 1).unwrap();
    let (train, validation, _) = dataset.split();
    Train {
        hidden: 8,
        epochs: 1,
        ..Default::default()
    }
    .fit(&train, &validation)
    .unwrap()
}

#[test]
fn validate_rejects_non_finite_mean() {
    let mut model = trained_model();
    model.mean[0] = f32::NAN;
    assert!(model.validate().is_err());
}

#[test]
fn validate_rejects_single_bin_and_empty_taxonomy() {
    let mut model = trained_model();
    model.bins = 1;
    assert!(model.validate().is_err());

    let mut model = trained_model();
    model.taxonomy.classes.clear();
    model.b.no = 0;
    model.b.w.clear();
    model.b.b.clear();
    assert!(model.validate().is_err(), "empty taxonomy accepted");
}
