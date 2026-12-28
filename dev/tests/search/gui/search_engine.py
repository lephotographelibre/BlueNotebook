"""Moteur de recherche plein texte, volontairement simple.

Aucun index, aucun cache : les fichiers sont relus à chaque recherche.
L'interface graphique n'utilise que SearchEngine (search, read) et find_matches :
c'est la seule surface à conserver pour remplacer ce moteur plus tard.
"""

import logging
import os
import re
import time
from dataclasses import dataclass
from pathlib import Path

EXTENSIONS = {".md", ".markdown"}
MATCH_ALL = "*"
log = logging.getLogger("search.engine")


@dataclass(frozen=True)
class SearchResult:
    path: Path        # chemin complet
    name: str         # nom du fichier sans extension
    directory: str    # répertoire, relatif à la racine de recherche


def find_matches(text, query, exact=False):
    """Positions (début, fin) de `query` dans `text`. Exact = respecte la casse."""
    if not query or query == MATCH_ALL:
        return []
    flags = 0 if exact else re.IGNORECASE
    return [m.span() for m in re.finditer(re.escape(query), text, flags)]


class SearchEngine:
    def __init__(self, root):
        self.root = Path(root).expanduser().resolve()

    def read(self, path):
        return Path(path).read_text(encoding="utf-8-sig", errors="replace")

    def _files(self):
        def walk_error(error):
            log.warning("répertoire illisible : %s", error)

        for folder, subfolders, names in os.walk(self.root, onerror=walk_error):
            log.debug("dossier %s : %d fichier(s), %d sous-dossier(s)",
                      folder, len(names), len(subfolders))
            # Ignore les répertoires cachés (.git, .trash...)
            subfolders[:] = [d for d in subfolders if not d.startswith(".")]
            for name in names:
                path = Path(folder, name)
                if not name.startswith(".") and path.suffix.lower() in EXTENSIONS:
                    yield path

    def search(self, query, exact=False):
        log.info("recherche %r (exact=%s) dans %s", query, exact, self.root)
        start = time.perf_counter()
        results, scanned = [], 0
        for path in self._files():
            scanned += 1
            if query != MATCH_ALL:
                try:
                    count = len(find_matches(self.read(path), query, exact))
                except OSError as error:
                    log.warning("fichier illisible %s : %s", path, error)
                    continue
                log.debug("  %s : %d occurrence(s)", path, count)
                if not count:
                    continue
            relative = path.parent.relative_to(self.root)
            directory = self.root.name if relative == Path(".") else relative.as_posix()
            results.append(SearchResult(path, path.stem, directory))
        log.info("%d fichier(s) analysé(s), %d trouvé(s) en %.2f s",
                 scanned, len(results), time.perf_counter() - start)
        if not scanned:
            log.warning("aucun fichier %s sous %s", "/".join(sorted(EXTENSIONS)), self.root)
        return sorted(results, key=lambda r: (r.directory.lower(), r.name.lower()))
