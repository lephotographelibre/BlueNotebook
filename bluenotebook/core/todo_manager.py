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

Ajout d'une tâche @@TODO dans une note, recherche et passage à @@DONE, sans interface."""

import io
import re
from pathlib import Path

from .tag_indexer import LIST_MARKER_PATTERN, iter_line_tags

TODO_TAG = "@@TODO"
DONE_TAG = "@@DONE"

# Case vide en début d'élément de liste ; le groupe 1 est l'espace à cocher
EMPTY_CHECKBOX_PATTERN = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+\[( )\]\s")

HEADING_PATTERN = re.compile(r"^ {0,3}#{1,6}\s+(.*?)\s*$")
RULE_PATTERN = re.compile(r"^ {0,3}([-*_])(?:\s*\1){2,}\s*$")
FENCE_PATTERN = re.compile(r"^ {0,3}(`{3,}|~{3,})")
LIST_ITEM_PATTERN = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s")
YEAR_PATTERN = re.compile(r"\b\d{4}\b")
SECTION_RULE = "_" * 62  # même trait que dans les modèles


class AlreadyTaskError(Exception):
    """Le texte sélectionné contient déjà @@TODO ou @@DONE."""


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


def build_task_lines(selected_text):
    """
    Transforme un texte sélectionné en tâches, une par ligne non vide.

    Les puces, numéros, cases à cocher et dièses de titre en début de ligne sont
    retirés. Les lignes sans lettre ni chiffre (traits, puces seules) sont ignorées.

    :raises AlreadyTaskError: si le texte contient déjà @@TODO ou @@DONE.
    """
    tasks = []
    # splitlines reconnaît aussi les séparateurs de lignes de Qt (U+2029, U+2028)
    for line in selected_text.splitlines():
        if any(tag in (TODO_TAG, DONE_TAG) for tag, _, _ in iter_line_tags(line)):
            raise AlreadyTaskError()
        text = LIST_MARKER_PATTERN.sub("", line)
        text = re.sub(r"^\s*#{1,6}\s+", "", text)
        text = _comparable(text)
        if any(char.isalnum() for char in text):
            tasks.append(f"- [ ] {TODO_TAG} {text}")
    return tasks


def _clean_input(text):
    """Met une saisie sur une ligne et retire la puce et le @@TODO de début."""
    line = " ".join(text.splitlines())
    line = LIST_MARKER_PATTERN.sub("", line).strip()
    for tag, _, match in iter_line_tags(line):
        if tag == TODO_TAG and match.start() == 0:
            line = line[match.end() :].strip()
        break
    return line


def has_task_text(text):
    """Indique si une saisie contient du texte, en dehors du @@TODO de début."""
    return any(char.isalnum() for char in _clean_input(text))


def build_task_line(text):
    """
    Transforme une saisie en une seule tâche.

    :raises AlreadyTaskError: si le texte contient encore @@TODO ou @@DONE.
    """
    return build_task_lines(_clean_input(text))[0]


def insert_tasks(text, tasks):
    """Renvoie le texte d'une note avec les tâches ajoutées à sa section TODO."""
    start, end, new_text = find_task_insertion(text, tasks)
    return text[:start] + new_text + text[end:]


def add_tasks_to_file(file_path, tasks):
    """
    Ajoute des tâches dans le fichier d'une note, en gardant ses fins de ligne.

    :raises OSError, UnicodeDecodeError: si la note ne peut pas être lue ou écrite.
    """
    path = Path(file_path)
    text = path.read_bytes().decode("utf-8")
    has_crlf = "\r\n" in text
    text = insert_tasks(text.replace("\r\n", "\n"), tasks)
    if has_crlf:
        text = text.replace("\n", "\r\n")
    path.write_bytes(text.encode("utf-8"))


def find_task_insertion(text, tasks):
    """
    Prépare l'ajout de tâches dans la section TODO d'une note.

    Les tâches sont placées après la dernière de la section. Sans section TODO, elle
    est créée sous le titre contenant la date, ou à défaut au début de la note.

    :param text: texte de la note, avec des fins de ligne « \\n ».
    :param tasks: lignes renvoyées par build_task_lines.
    :return: remplacement (début, fin, nouveau texte), pour MarkdownEditor.apply_edits.
    """
    lines = text.split("\n")
    block = "\n".join(tasks)
    plain = _lines_outside_code(lines)

    for index, line in enumerate(lines):
        if plain[index] and _is_todo_heading(line):
            break
    else:
        return _build_new_section(lines, block)

    last = _find_last_item(lines, plain, index)
    if last is not None:
        position = _line_end(lines, last)
        return position, position, f"\n{block}"

    # Section vide : une ligne vide sépare les tâches du titre et de la suite
    position = _line_end(lines, index)
    has_text_below = index + 1 < len(lines) and lines[index + 1].strip()
    return position, position, f"\n\n{block}" + ("\n" if has_text_below else "")


def _lines_outside_code(lines):
    """Indique pour chaque ligne si elle est hors d'un bloc de code."""
    outside = []
    fence = None
    for line in lines:
        match = FENCE_PATTERN.match(line)
        outside.append(fence is None and not match)
        if not match:
            continue
        marker = match.group(1)
        if fence is None:
            fence = marker
        elif marker.startswith(fence) and not line[match.end() :].strip():
            fence = None
    return outside


def _is_todo_heading(line):
    """Reconnaît « # TODO », quels que soient le niveau, la casse et la décoration."""
    match = HEADING_PATTERN.match(line)
    return bool(match) and re.sub(r"[\W_]", "", match.group(1)).casefold() == "todo"


def _find_last_item(lines, plain, heading_index):
    """Dernière ligne du dernier élément de liste de la section, ou None."""
    last = None
    for index in range(heading_index + 1, len(lines)):
        line = lines[index]
        if plain[index]:
            if HEADING_PATTERN.match(line) or RULE_PATTERN.match(line):
                break
            if LIST_ITEM_PATTERN.match(line):
                last = index
                continue
        # Suite de l'élément : ligne collée à la précédente
        if last == index - 1 and line.strip():
            last = index
    return last


def _build_new_section(lines, block):
    """Prépare la création de la section TODO."""
    index = 0
    while index < len(lines) and _is_blank_or_rule(lines[index]):
        index += 1

    title = HEADING_PATTERN.match(lines[index]) if index < len(lines) else None
    section = f"# TODO\n\n{block}"
    if title and YEAR_PATTERN.search(title.group(1)):
        # Sous la date, et sous le trait qui la suit dans les modèles
        after_title = index
        index += 1
        while index < len(lines) and _is_blank_or_rule(lines[index]):
            if lines[index].strip():
                after_title = index
            index += 1
        position = _line_end(lines, after_title)
        next_index = after_title + 1
        has_text_below = next_index < len(lines) and lines[next_index].strip()
        prefix, suffix = "\n\n", "\n" if has_text_below else ""
    else:
        position = 0
        index = 0
        prefix, suffix = "", "\n\n"

    rest = [line for line in lines[index:] if line.strip()]
    if not rest:
        return position, position, prefix + section
    if not HEADING_PATTERN.match(rest[0]) and not RULE_PATTERN.match(rest[0]):
        # Un trait évite que le texte qui suit se retrouve dans la section TODO
        section += f"\n\n{SECTION_RULE}"
    return position, position, prefix + section + suffix


def _is_blank_or_rule(line):
    return not line.strip() or bool(RULE_PATTERN.match(line))


def _line_end(lines, index):
    """Position de la fin de la ligne dans le texte, avant son saut de ligne."""
    return sum(len(line) + 1 for line in lines[:index]) + len(lines[index])
