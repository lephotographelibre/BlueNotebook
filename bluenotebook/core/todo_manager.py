"""
# Copyright (C) 2027 Jean-Marc DIGNE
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

Recherche d'une tâche @@TODO dans le texte d'une note et passage à @@DONE, sans interface."""

import io
import re
from pathlib import Path

from .tag_indexer import iter_line_tags

TODO_TAG = "@@TODO"
DONE_TAG = "@@DONE"

# Case vide en début d'élément de liste ; le groupe 1 est l'espace à cocher
EMPTY_CHECKBOX_PATTERN = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+\[( )\]\s")


class TaskNotFoundError(Exception):
    """La tâche est introuvable dans la note, ou présente plusieurs fois."""


def _comparable(context):
    """L'éditeur remplace les espaces insécables par des espaces ordinaires."""
    return context.replace("\u00a0", " ").strip()


def find_task_edits(text, line_number, context):
    """
    Cherche la tâche et renvoie les remplacements qui la terminent.

    La ligne indiquée est essayée en premier. Si la tâche n'y est plus, elle est
    cherchée dans toute la note et n'est retenue que si elle y est unique.

    :param text: texte de la note, avec ses fins de ligne d'origine.
    :param line_number: numéro de ligne donné par l'index (à partir de 1).
    :param context: texte associé à la tâche dans l'index.
    :return: liste de (début, fin, nouveau texte), dans l'ordre du texte.
    :raises TaskNotFoundError: si la tâche ne peut pas être désignée sans doute.
    """
    expected = _comparable(context)
    candidates = []
    offset = 0

    # newline="" : mêmes lignes que l'index, sans convertir les fins de ligne
    for number, line in enumerate(io.StringIO(text, newline=""), 1):
        todos = [
            (tag_context, match)
            for tag, tag_context, match in iter_line_tags(line)
            if tag == TODO_TAG
        ]
        found = [
            _build_edits(line, offset, match, is_last=len(todos) == 1)
            for tag_context, match in todos
            if _comparable(tag_context) == expected
        ]
        if found and number == line_number:
            return found[0]
        candidates.extend(found)
        offset += len(line)

    if len(candidates) != 1:
        raise TaskNotFoundError()
    return candidates[0]


def _build_edits(line, offset, match, is_last):
    """Prépare le remplacement du tag et, pour la dernière tâche, coche la case."""
    edits = []
    checkbox = EMPTY_CHECKBOX_PATTERN.match(line) if is_last else None
    if checkbox:
        edits.append((offset + checkbox.start(1), offset + checkbox.end(1), "x"))
    edits.append((offset + match.start(), offset + match.end(), DONE_TAG))
    return edits


def complete_task_in_file(file_path, line_number, context):
    """
    Termine une tâche directement dans le fichier d'une note.

    :raises TaskNotFoundError: si la tâche ne peut pas être désignée sans doute.
    :raises OSError, UnicodeDecodeError: si la note ne peut pas être lue ou écrite.
    """
    path = Path(file_path)
    # Lecture et écriture en octets pour conserver les fins de ligne
    text = path.read_bytes().decode("utf-8")
    for start, end, new_text in reversed(find_task_edits(text, line_number, context)):
        text = text[:start] + new_text + text[end:]
    path.write_bytes(text.encode("utf-8"))
