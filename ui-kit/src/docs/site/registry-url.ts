/** The registry is served next to these docs (public/r). Wherever the docs are hosted publicly,
 *  the install commands point at that host automatically. */
export function registryBase() {
  try {
    const { origin, pathname } = window.location;
    if (!/^https?:/.test(origin)) return "https://YOUR-DOCS-HOST/r";
    return `${origin}${pathname.replace(/[^/]*$/, "")}r`;
  } catch {
    return "https://YOUR-DOCS-HOST/r";
  }
}
