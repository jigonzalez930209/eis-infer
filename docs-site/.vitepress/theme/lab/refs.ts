// Citation helpers: author-year labels and the lookup of a bibliography key.
import refs from "../references.json";

export interface Reference {
  authors: string;
  title: string;
  venue: string;
  year: string;
  edition: string | null;
}

const table = refs as Record<string, Reference>;

export function reference(key: string): Reference | null {
  return table[key] ?? null;
}

/** The first author's surname, with "et al." beyond two authors. */
export function citationLabel(key: string): string {
  const ref = reference(key);
  if (!ref) return "?";
  // Editor marks such as "(Eds.)" are not part of any surname.
  const names = ref.authors
    .replace(/\s*\([^)]*\)/g, "")
    .split(/,\s*| and /)
    .map((n) => n.trim())
    .filter(Boolean);
  const surname = (names[0] ?? "").split(/\s+/).pop() ?? "";
  const more = names.length > 2 ? " et al." : names.length === 2 ? " and " + (names[1].split(/\s+/).pop() ?? "") : "";
  return `${surname}${more}, ${ref.year}`;
}

/** Keys missing from the bibliography: reported in the browser console. */
export function missing(keys: string[]): string[] {
  return keys.filter((k) => !table[k]);
}
