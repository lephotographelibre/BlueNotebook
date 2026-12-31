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

Syntaxe de la saisie :
- pain levain, pain ET levain : les deux mots, n'importe où dans le document ;
- pain OU brioche : au moins un des deux (ET est prioritaire sur OU) ;
- "pain au levain" : l'expression ;
- pain -levain, pain SAUF levain : le premier mot sans le second.
Les opérateurs (AND/ET, OR/OU, NOT/SAUF) s'écrivent en majuscules.

parse_query analyse la saisie, matches décide si un document est retenu et
find_matches donne les positions à surligner. Ce module ne dépend pas de Qt."""

import os
import re
import unicodedata
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

TEXT_EXTENSIONS = {".md", ".markdown", ".txt"}
DOCUMENT_EXTENSIONS = {".pdf", ".epub", ".html", ".htm"}
MATCH_ALL = "*"

_AND = {"AND", "ET"}
_OR = {"OR", "OU"}
_NOT = {"NOT", "SAUF"}
# Expression entre guillemets (le dernier peut manquer), éventuellement exclue, ou mot
_ELEMENT = re.compile(r'(-?)["“”]([^"“”]*)["“”]?|(\S+)')
_LIGATURES = str.maketrans({"œ": "oe", "Œ": "OE", "æ": "ae", "Æ": "AE"})


@dataclass(frozen=True)
class SearchCriteria:
    """Paramètres d'une recherche."""

    query: str = MATCH_ALL  # saisie brute, voir parse_query
    match_case: bool = False
    match_accents: bool = False


@dataclass(frozen=True)
class SearchResult:
    path: Path  # chemin complet
    name: str  # nom affiché (sans extension pour les notes Markdown)
    directory: str  # répertoire, relatif au journal


@dataclass(frozen=True)
class Term:
    """Mot ou expression à trouver, ou à exclure si `negated`."""

    text: str
    negated: bool = False


@lru_cache(maxsize=32)
def parse_query(query):
    """Analyse la saisie et renvoie les groupes OU, chacun étant un tuple de Term.

    Les termes d'un groupe sont reliés par ET. Aucun groupe = tous les documents.
    Une saisie incomplète est tolérée : ce qui est superflu est ignoré.
    """
    query = query.strip()
    if not query or query == MATCH_ALL:
        return ()

    groups = [[]]
    negated = False  # un SAUF attend son terme
    for match in _ELEMENT.finditer(query):
        dash, phrase, word = match.groups()
        if word in _AND:
            continue
        if word in _OR:
            groups.append([])
            negated = False
            continue
        if word in _NOT:
            negated = True
            continue

        if word is None:
            text = phrase
        elif word.startswith("-") and word.strip("-"):
            dash, text = "-", word[1:]
        else:
            text = word
        if text.strip():
            groups[-1].append(Term(text, negated or bool(dash)))
            negated = False

    groups = tuple(tuple(group) for group in groups if group)
    return groups or ((Term(query),),)


@lru_cache(maxsize=4096)
def _strip_char(char):
    """Retire l'accent d'un caractère ou sépare sa ligature : « œ » -> « oe »."""
    decomposed = unicodedata.normalize("NFD", char).translate(_LIGATURES)
    return "".join(c for c in decomposed if not unicodedata.combining(c))


def _strip_accents(text):
    """Retire les accents et sépare les ligatures : « cœur été » -> « coeur ete »."""
    if text.isascii():
        return text
    # Bien plus rapide que de normaliser tout le texte : peu de caractères diffèrent
    for char in set(text):
        if not char.isascii() and _strip_char(char) != char:
            text = text.replace(char, _strip_char(char))
    return text


@lru_cache(maxsize=128)
def _pattern(text, match_case, match_accents):
    """Compile le motif d'un terme. Un espace y vaut un ou plusieurs espacements."""
    if not match_accents:
        # Un terme fait seulement d'accents deviendrait vide et correspondrait partout
        text = _strip_accents(text) or text
    pattern = r"\s+".join(re.escape(part) for part in re.split(r"\s+", text))
    return re.compile(pattern, 0 if match_case else re.IGNORECASE)


def matches(text, criteria):
    """Indique si `text` satisfait au moins un groupe de la recherche."""
    groups = parse_query(criteria.query)
    if not groups:
        return True
    if not criteria.match_accents:
        text = _strip_accents(text)

    def is_satisfied(term):
        pattern = _pattern(term.text, criteria.match_case, criteria.match_accents)
        return bool(pattern.search(text)) != term.negated

    return any(all(is_satisfied(term) for term in group) for group in groups)


def find_matches(text, criteria):
    """Renvoie les positions (début, fin) des termes positifs dans `text`.

    Les positions sont triées et disjointes : les chevauchements sont fusionnés.
    """
    terms = {t.text for g in parse_query(criteria.query) for t in g if not t.negated}
    if not terms:
        return []

    origins = None  # indice d'origine de chaque caractère, si le texte est transformé
    searched = text
    if not criteria.match_accents and not text.isascii():
        stripped = {char: _strip_char(char) for char in set(text)}
        searched = "".join(stripped[char] for char in text)
        origins = [i for i, char in enumerate(text) for _ in stripped[char]]
        origins.append(len(text))

    spans = []
    for term in terms:
        pattern = _pattern(term, criteria.match_case, criteria.match_accents)
        for match in pattern.finditer(searched):
            start, end = match.span()
            if origins:
                # Inclut l'accent stocké séparément et la ligature entière
                start, end = origins[start], max(origins[end - 1] + 1, origins[end])
            spans.append((start, end))

    merged = []
    for start, end in sorted(spans):
        if merged and start < merged[-1][1]:
            merged[-1] = (merged[-1][0], max(end, merged[-1][1]))
        else:
            merged.append((start, end))
    return merged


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
        if not parse_query(criteria.query):
            return True  # tous les documents, sans les lire
        if not is_text_file(path):
            return matches(path.name, criteria)
        try:
            return matches(self.read(path), criteria)
        except OSError as error:
            print(f"⚠️ Search: unreadable file {path}: {error}")
            return False

    def _to_result(self, path):
        relative = path.parent.relative_to(self.root)
        directory = self.root.name if relative == Path(".") else relative.as_posix()
        is_markdown = path.suffix.lower() in {".md", ".markdown"}
        return SearchResult(path, path.stem if is_markdown else path.name, directory)
