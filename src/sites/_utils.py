"""Petits outils partages par les sites."""


def dedupe(results):
    """Retire les resultats de recherche en double (meme adresse)."""
    seen, out = set(), []
    for r in results:
        if r["url"] not in seen:
            seen.add(r["url"])
            out.append(r)
    return out
