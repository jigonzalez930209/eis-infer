//! Instrument connector framework: batch file sources for acquisition.
//!
//! Vendor-specific connectors implement [`SpectrumSource`]. The built-in
//! [`DirectorySource`] watches a directory for new exports, which covers
//! batch acquisition and file-drop integrations without vendor SDKs.

use eis_core::ingest::{ImportedSpectrum, IngestConfig, SpectrumMetadata};
use std::{
    collections::{HashSet, VecDeque},
    path::{Path, PathBuf},
};

/// A source of imported spectra.
pub trait SpectrumSource {
    /// Returns the next spectrum, or `None` when the source is exhausted.
    fn next_spectrum(&mut self) -> Option<anyhow::Result<ImportedSpectrum>>;
}

/// Directory connector: yields files with the configured extensions exactly
/// once, in alphabetical order per scan.
pub struct DirectorySource {
    directory: PathBuf,
    extensions: Vec<String>,
    ingest: IngestConfig,
    seen: HashSet<String>,
    pending: VecDeque<PathBuf>,
}

impl DirectorySource {
    /// Creates a source over `directory`; an empty extension list accepts all
    /// files.
    pub fn new(directory: impl AsRef<Path>, extensions: &[&str], ingest: IngestConfig) -> Self {
        Self {
            directory: directory.as_ref().to_path_buf(),
            extensions: extensions
                .iter()
                .map(|ext| ext.to_ascii_lowercase())
                .collect(),
            ingest,
            seen: HashSet::new(),
            pending: VecDeque::new(),
        }
    }

    /// Scans the directory and queues files not seen before.
    ///
    /// # Errors
    ///
    /// Fails if the directory cannot be read.
    pub fn scan(&mut self) -> anyhow::Result<usize> {
        let mut found = Vec::new();
        for entry in std::fs::read_dir(&self.directory)? {
            let entry = entry?;
            let path = entry.path();
            if !path.is_file() {
                continue;
            }
            let name = path
                .file_name()
                .map(|name| name.to_string_lossy().to_string())
                .unwrap_or_default();
            if self.seen.contains(&name) {
                continue;
            }
            if !self.extensions.is_empty()
                && !self
                    .extensions
                    .iter()
                    .any(|ext| name.to_ascii_lowercase().ends_with(ext))
            {
                continue;
            }
            self.seen.insert(name);
            found.push(path);
        }
        found.sort();
        let count = found.len();
        self.pending.extend(found);
        Ok(count)
    }

    /// Number of files waiting to be consumed.
    pub fn pending_len(&self) -> usize {
        self.pending.len()
    }
}

impl SpectrumSource for DirectorySource {
    fn next_spectrum(&mut self) -> Option<anyhow::Result<ImportedSpectrum>> {
        let path = self.pending.pop_front()?;
        let mut imported = match ImportedSpectrum::from_csv_path(&path, &self.ingest) {
            Ok(imported) => imported,
            Err(error) => return Some(Err(error)),
        };
        // Metadata sidecar next to the data file.
        let sidecar = path.with_extension("metadata.json");
        if sidecar.exists() {
            match SpectrumMetadata::from_json(&sidecar) {
                Ok(metadata) => imported.metadata = metadata,
                Err(error) => return Some(Err(error)),
            }
        }
        Some(Ok(imported))
    }
}
