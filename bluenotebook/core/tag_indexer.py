"""
# Copyright (C) 2025 Jean-Marc DIGNE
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


Module pour l'indexation asynchrone des tags dans le journal.
"""

import os
import csv
import json
import re
import unicodedata
from pathlib import Path
from PyQt5.QtCore import QObject, pyqtSignal, QRunnable, pyqtSlot


# Ne capture que le tag, pour trouver tous ceux d'une même ligne
TAG_PATTERN = re.compile(r"@@\w{2,}\b")
# Puce ou numéro de liste, suivi ou non d'une case à cocher
LIST_MARKER_PATTERN = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+(?:\[[ xX]\]\s+)?")


def normalize_tag(tag):
    """Met un tag en majuscules sans accents : @@météo et @@Météo donnent @@METEO."""
    nfkd_form = unicodedata.normalize("NFKD", tag[2:])
    without_accents = "".join(c for c in nfkd_form if not unicodedata.combining(c))
    return f"@@{without_accents.upper()}"


def get_tag_context(line, match):
    """Renvoie le texte qui suit le tag ou, s'il est vide, celui qui le précède."""
    after = line[match.end() :].strip()
    if after:
        return after
    return LIST_MARKER_PATTERN.sub("", line[: match.start()]).strip()


def iter_line_tags(line):
    """Parcourt les tags d'une ligne : (tag normalisé, texte associé, match)."""
    for match in TAG_PATTERN.finditer(line):
        yield normalize_tag(match.group()), get_tag_context(line, match), match


class IndexerSignals(QObject):
    """
    Définit les signaux disponibles pour un QRunnable.
    Hériter de QObject est nécessaire pour la définition des signaux.
    """

    finished = pyqtSignal(int, str)  # Signal émis à la fin, avec le nombre de tags uniques et le chemin du journal


class TagIndexer(QRunnable):
    """
    Worker QRunnable qui scanne les fichiers d'un répertoire de journal,
    extrait les tags et crée un fichier d'index.
    """

    def __init__(self, journal_directory: Path):
        super().__init__()
        self.journal_directory = journal_directory
        self.signals = IndexerSignals()

    @pyqtSlot()
    def run(self):
        """
        Logique d'indexation exécutée dans le thread.
        """
        if not self.journal_directory or not self.journal_directory.is_dir():
            self.signals.finished.emit(0, str(self.journal_directory) if self.journal_directory else "")
            return

        all_tags_info = []
        unique_tags = set()

        try:
            # Parcourir tous les fichiers .md du répertoire
            for file_path in self.journal_directory.glob("*.md"):
                try:
                    line_number = 0
                    with open(file_path, "r", encoding="utf-8") as f:
                        for line_number, line in enumerate(f, 1):
                            for normalized_tag, context, _ in iter_line_tags(line):
                                # Stocker les données structurées
                                all_tags_info.append(
                                    {
                                        "tag": normalized_tag,
                                        "context": context,
                                        "filename": file_path.name,
                                        "line": line_number,
                                    }
                                )
                                unique_tags.add(normalized_tag)
                except Exception:
                    # Ignorer les fichiers qui ne peuvent pas être lus
                    continue

            # L'index est réécrit même sans aucun tag, pour ne pas garder les anciens
            # Trier la liste par ordre alphabétique des tags
            all_tags_info.sort(key=lambda x: x["tag"])

            self._write_text_index(all_tags_info)
            self._write_csv_index(all_tags_info)
            self._write_json_index(all_tags_info)

            # Émettre le signal de fin avec le nombre de tags uniques
            self.signals.finished.emit(len(unique_tags), str(self.journal_directory))

        except Exception as e:
            print(f"❌ Error indexing tags: {e}")
            self.signals.finished.emit(-1, str(self.journal_directory))  # Émettre -1 en cas d'erreur

    def _write_text_index(self, all_tags_info):
        """Écrit l'index au format texte simple."""
        index_file_path = self.journal_directory / "index_tags.txt"
        if index_file_path.exists():
            backup_path = self.journal_directory / "index_tags.txt.SAVE"
            try:
                index_file_path.rename(backup_path)
            except OSError:
                pass

        all_tags_data = [
            f"{info['tag']}++{info['context']}++{info['filename']}"
            for info in all_tags_info
        ]
        with open(index_file_path, "w", encoding="utf-8") as f:
            f.write("\n".join(all_tags_data))

    def _write_csv_index(self, all_tags_info):
        """Écrit l'index au format CSV."""
        index_file_path = self.journal_directory / "index_tags.csv"
        if index_file_path.exists():
            backup_path = self.journal_directory / "index_tags.csv.SAVE"
            try:
                index_file_path.rename(backup_path)
            except OSError:
                pass

        with open(index_file_path, "w", newline="", encoding="utf-8") as csvfile:
            fieldnames = ["tag", "context", "filename", "line"]
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(all_tags_info)

    def _write_json_index(self, all_tags_info):
        """Écrit l'index au format JSON."""
        index_file_path = self.journal_directory / "index_tags.json"
        if index_file_path.exists():
            backup_path = self.journal_directory / "index_tags.json.SAVE"
            try:
                index_file_path.rename(backup_path)
            except OSError:
                pass

        json_data = {}
        for info in all_tags_info:
            tag = info["tag"]
            if tag not in json_data:
                json_data[tag] = {"occurrences": 0, "details": []}

            # Extraire et formater la date depuis le nom de fichier
            date_str = ""
            filename_base = Path(info["filename"]).stem  # ex: "20240928"
            if len(filename_base) == 8 and filename_base.isdigit():
                year = filename_base[0:4]
                month = filename_base[4:6]
                day = filename_base[6:8]
                date_str = f"{year}-{month}-{day}"  # Format ISO 8601

            json_data[tag]["details"].append(
                {
                    "context": info["context"],
                    "filename": info["filename"],
                    "date": date_str,
                    "line": info["line"],
                }
            )
            json_data[tag]["occurrences"] += 1

        with open(index_file_path, "w", encoding="utf-8") as f:
            json.dump(json_data, f, indent=2, ensure_ascii=False)


def start_tag_indexing(journal_directory, pool, on_finished):
    """Fonction utilitaire pour démarrer l'indexation."""
    if journal_directory:
        print(f"🚀 Tag indexing has begun for: {journal_directory}")
        indexer = TagIndexer(journal_directory)
        indexer.signals.finished.connect(on_finished)
        pool.start(indexer)
