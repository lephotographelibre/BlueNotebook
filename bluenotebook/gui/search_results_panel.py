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

Panneau d'affichage des résultats de recherche de BlueNotebook
"""

from PyQt5.QtCore import pyqtSignal, Qt
from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QTreeWidget,
    QTreeWidgetItem,
    QHeaderView,
    QMenu,
)


class SearchResultsPanel(QWidget):
    """Panneau qui affiche les résultats d'une recherche par tag ou mot."""

    item_selected = pyqtSignal(str, int)
    refresh_requested = pyqtSignal()
    # Tâche à terminer : nom de la note, numéro de ligne, texte de la tâche
    task_done_requested = pyqtSignal(str, int, str)
    add_task_requested = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.is_todo_list = False
        self.offers_add_task = False  # action « Ajouter », activée par le panneau TODO
        self.add_task_enabled = False
        self.setup_ui()
        self.results_tree.itemDoubleClicked.connect(self.on_item_double_clicked)
        self.results_tree.customContextMenuRequested.connect(self.show_task_menu)

    def setup_ui(self):
        """Configuration de l'interface utilisateur du panneau."""
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 5, 0, 0)
        layout.setSpacing(5)

        self.label = QLabel(self.tr("🔍 Résultats de la Recherche"))
        font = self.label.font()
        font.setBold(True)
        self.label.setFont(font)
        self.label.setCursor(Qt.PointingHandCursor)
        self.label.setToolTip(self.tr("Cliquez pour rafraîchir l'index des tags"))
        self.label.mousePressEvent = self.on_title_clicked

        self.label.setMaximumHeight(35)
        layout.addWidget(self.label)

        self.results_tree = QTreeWidget()
        self.results_tree.setColumnCount(2)
        self.results_tree.setHeaderLabels([self.tr("Date"), self.tr("Texte")])
        self.results_tree.header().setSectionResizeMode(0, QHeaderView.ResizeToContents)
        self.results_tree.header().setSectionResizeMode(1, QHeaderView.Stretch)
        self.results_tree.setSortingEnabled(True)
        self.results_tree.sortByColumn(0, Qt.DescendingOrder)
        self.results_tree.setContextMenuPolicy(Qt.CustomContextMenu)
        # Sinon, un clic droit sur un en-tête ouvre le menu d'une tâche de la liste
        self.results_tree.header().setContextMenuPolicy(Qt.PreventContextMenu)
        layout.addWidget(self.results_tree)

        self.setLayout(layout)

    def update_results(self, results: list, search_query: str):
        """Met à jour la liste des résultats."""
        self.is_todo_list = search_query.lower() == "@@todo"
        if self.is_todo_list:
            self.label.setText(self.tr("✔ Liste des Tâches @@TODO "))
        else:
            self.label.setText(self.tr("🔍 Résultats de la Recherche"))

        items = []
        for date, context, filename, line in results:
            item = QTreeWidgetItem([date, context])
            item.setData(0, Qt.UserRole, (filename, line, context))
            item.setToolTip(0, filename)
            item.setToolTip(1, filename)
            items.append(item)

        # Issue #229 : remplir la liste pendant que le tri est actif pouvait laisser
        # une ligne affichée en double. Le tri choisi est rétabli ensuite.
        self.results_tree.setUpdatesEnabled(False)
        try:
            self.results_tree.setSortingEnabled(False)
            self.results_tree.clear()
            self.results_tree.addTopLevelItems(items)
            self.results_tree.setSortingEnabled(True)
            self.results_tree.doItemsLayout()
        finally:
            self.results_tree.setUpdatesEnabled(True)

    def on_item_double_clicked(self, item, column):
        """Émet un signal lorsqu'un élément est double-cliqué."""
        filename, line, _ = item.data(0, Qt.UserRole)
        self.item_selected.emit(filename, line)

    def show_task_menu(self, position):
        """Affiche le menu de la liste : « Terminé » sur une tâche, et « Ajouter »."""
        item = self.results_tree.itemAt(position) if self.is_todo_list else None
        self._show_menu(self.results_tree.viewport().mapToGlobal(position), item)

    def contextMenuEvent(self, event):
        """Affiche le menu « Ajouter » sur le titre et la bande à sa droite."""
        if event.pos().y() <= self.label.geometry().bottom():
            self._show_menu(event.globalPos())

    def _show_menu(self, global_position, item=None):
        """Ouvre le menu contextuel, s'il contient au moins une action."""
        if item is None and not self.offers_add_task:
            return

        menu = QMenu(self)
        done_action = add_action = task = None
        if item is not None:
            self.results_tree.setCurrentItem(item)
            # Lu avant l'ouverture du menu : une indexation peut vider la liste
            task = item.data(0, Qt.UserRole)
            done_action = menu.addAction(self.tr("✅ Terminé"))
        if self.offers_add_task:
            add_action = menu.addAction(self.tr("Ajouter une tâche @@TODO"))
            add_action.setEnabled(self.add_task_enabled)

        chosen = menu.exec_(global_position)
        menu.deleteLater()
        if chosen is None:
            return
        if chosen is done_action:
            self.task_done_requested.emit(*task)
        elif chosen is add_action:
            self.add_task_requested.emit()

    def on_title_clicked(self, event):
        """Émet un signal lorsque le titre est cliqué (bouton gauche seulement)."""
        if event.button() == Qt.LeftButton:
            self.refresh_requested.emit()
