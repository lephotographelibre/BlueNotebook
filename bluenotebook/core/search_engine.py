"""
# Copyright (C) 2026 Jean-Marc DIGNE
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.

Moteur de recherche plein texte du journal, volontairement simple.

Aucun index, aucun cache : les fichiers sont relus à chaque recherche.
- notes (.md, .markdown, .txt) : recherche dans le contenu ;
- autres documents (.pdf, .epub, .html, .htm) : recherche dans le nom du fichier.

L'interface graphique n'utilise que SearchCriteria, SearchEngine et find_matches."""

import os
import re
from dataclasses import dataclass
from pathlib import Path

TEXT_EXTENSIONS = {".md", ".markdown", ".txt"}
DOCUMENT_EXTENSIONS = {".pdf", ".epub", ".html", ".htm"}
MATCH_ALL = "*"


@dataclass(frozen=True)
class SearchCriteria:
    """Paramètres d'une recherche. Les futurs critères (AND, OR...) s'ajoutent ici."""

    query: str = MATCH_ALL
    exact: bool = False  # True = respecte la casse


@dataclass(frozen=True)
class SearchResult:
    path: Path  # chemin complet
    name: str  # nom affiché (sans extension pour les notes Markdown)
    directory: str  # répertoire, relatif au journal


def find_matches(text, criteria):
    """Renvoie les positions (début, fin) des occurrences dans `text`."""
    if not criteria.query or criteria.query == MATCH_ALL:
        return []
    flags = 0 if criteria.exact else re.IGNORECASE
    pattern = re.escape(criteria.query)
    return [match.span() for match in re.finditer(pattern, text, flags)]


def is_text_file(path):
    """Indique si le contenu du fichier est lisible comme du texte."""
    return Path(path).suffix.lower() in TEXT_EXTENSIONS


class SearchEngine:
    def __init__(self, root):
        self.root = Path(root)

    def read(self, path):
        """Lit une note. Lève OSError si le fichier est illisible."""
        return Path(path).read_text(encoding="utf-8-sig", errors="replace")

    def search(self, criteria):
        """Renvoie la liste triée des SearchResult correspondant aux critères."""
        results = [
            self._to_result(path)
            for path in self._files()
            if self._is_match(path, criteria)
        ]
        return sorted(results, key=lambda r: (r.directory.lower(), r.name.lower()))

    def _files(self):
        for folder, subfolders, names in os.walk(self.root):
            # Ignore les répertoires et fichiers cachés (.git, .trash...)
            subfolders[:] = [d for d in subfolders if not d.startswith(".")]
            for name in names:
                path = Path(folder, name)
                if name.startswith("."):
                    continue
                if path.suffix.lower() in TEXT_EXTENSIONS | DOCUMENT_EXTENSIONS:
                    yield path

    def _is_match(self, path, criteria):
        if not criteria.query or criteria.query == MATCH_ALL:
            return True
        if not is_text_file(path):
            return bool(find_matches(path.name, criteria))
        try:
            return bool(find_matches(self.read(path), criteria))
        except OSError as error:
            print(f"⚠️ Search: unreadable file {path}: {error}")
            return False

    def _to_result(self, path):
        relative = path.parent.relative_to(self.root)
        directory = self.root.name if relative == Path(".") else relative.as_posix()
        is_markdown = path.suffix.lower() in {".md", ".markdown"}
        return SearchResult(path, path.stem if is_markdown else path.name, directory)
