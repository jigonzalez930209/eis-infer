//! Base types for electrochemical impedance spectroscopy (EIS) spectra and
//! equivalent circuits with a series/parallel AST and recursive evaluation.
#![forbid(unsafe_code)]

pub mod canonical;
pub mod circuit;
pub mod derivative;
pub mod diffusion;
pub mod discrepancy;
pub mod edit;
pub mod element;
pub mod ingest;
pub mod limits;
pub mod math;
pub mod parameters;
pub mod scale;
pub mod spectrum;
pub mod split;

pub use canonical::{
    block_time_constant, canonicalize_series_time_constants, commutative_signature,
    equivalence_signature, index_free_signature,
};
pub use circuit::{Circuit, Element, ElementKind, Node, MAX_DEPTH, MAX_ELEMENTS};
pub use derivative::Gradient;
pub use discrepancy::{impedance_discrepancy, is_indistinguishable, ImpedanceDiscrepancy};
pub use ingest::{
    DuplicatePolicy, ImportedSpectrum, IngestConfig, Provenance, SignConvention, SpectrumMetadata,
    Transformation,
};
pub use limits::{in_band_form, Band};
pub use math::complex_tanh;
pub use parameters::ParameterOrder;
pub use scale::{
    has_leading_series_resistance, series_spine, strip_leading_series_resistance, DataScale,
};
pub use spectrum::{Point, Spectrum};
pub use split::{FrequencySplitPlan, SplitScheme};
