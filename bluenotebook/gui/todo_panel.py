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

Panneau TODO : liste permanente des tâches @@TODO du journal."""

from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtWidgets import QVBoxLayout, QWidget

from core.todo_manager import TODO_TAG
from .search_results_panel import SearchResultsPanel


class TodoPanel(QWidget):
    """Panneau qui affiche toujours les tâches @@TODO, quelle que soit la recherche."""

    # Mêmes signaux que le panneau de navigation
    file_open_requested = pyqtSignal(str, int)
    task_done_requested = pyqtSignal(str, int, str)
    refresh_requested = pyqtSignal()
    add_task_requested = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
        self.task_list.item_selected.connect(self.file_open_requested.emit)
        self.task_list.task_done_requested.connect(self.task_done_requested.emit)
        self.task_list.refresh_requested.connect(self.refresh_requested.emit)
        self.task_list.add_task_requested.connect(self.add_task_requested.emit)
        self.clear()

    def setup_ui(self):
        """Configuration de l'interface utilisateur du panneau."""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        self.task_list = SearchResultsPanel()
        self.task_list.offers_add_task = True
        # Titre en forme d'onglet, comme les autres panneaux
        self.task_list.label.setStyleSheet(
            """
            QLabel {
                background-color: #f6f8fa;
                padding: 8px 12px;
                font-weight: bold;
                color: #24292e;
                border: 1px solid #d1d5da;
                border-bottom: none;
                border-top-left-radius: 6px;
                border-top-right-radius: 6px;
            }
        """
        )
        self.task_list.layout().setAlignment(self.task_list.label, Qt.AlignLeft)
        layout.addWidget(self.task_list)

    def update_tasks(self, tasks: list):
        """Affiche les tâches : liste de (date, texte, nom de la note, ligne)."""
        self.task_list.update_results(tasks, TODO_TAG)

    def set_add_task_enabled(self, enabled: bool):
        """Active « Ajouter une tâche », possible seulement avec un journal ouvert."""
        self.task_list.add_task_enabled = enabled

    def clear(self):
        """Vide la liste des tâches."""
        self.update_tasks([])
