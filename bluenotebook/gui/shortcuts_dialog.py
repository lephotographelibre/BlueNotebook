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

Fenêtre affichant le tableau des raccourcis clavier de l'application."""

from PyQt5.QtGui import QKeySequence
from PyQt5.QtWidgets import (
    QAbstractItemView,
    QDialog,
    QDialogButtonBox,
    QHeaderView,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
)


class ShortcutsDialog(QDialog):
    """Tableau des raccourcis clavier et de leur définition."""

    def __init__(self, actions, parent=None):
        """
        :param actions: actions de l'application ; seules celles qui ont un
            raccourci sont affichées, le tableau reste donc toujours à jour.
        """
        super().__init__(parent)
        self.setWindowTitle(self.tr("Raccourcis clavier"))
        self.resize(560, 640)

        rows = [
            (
                action.shortcut().toString(QKeySequence.NativeText),
                action.text().replace("&", "").rstrip(". "),
            )
            for action in actions
            if not action.shortcut().isEmpty()
        ]
        # Touches gérées directement par le lecteur PDF, sans action associée
        rows += [
            (self._key_text("Ctrl+C"), self.tr("Lecteur PDF : copier la sélection")),
            (self._key_text("Ctrl+A"), self.tr("Lecteur PDF : sélectionner la page")),
            (self._key_text("Esc"), self.tr("Lecteur PDF : annuler la sélection")),
        ]

        table = QTableWidget(len(rows), 2)
        table.setHorizontalHeaderLabels([self.tr("Raccourci"), self.tr("Définition")])
        for row, texts in enumerate(rows):
            for column, text in enumerate(texts):
                table.setItem(row, column, QTableWidgetItem(text))
        table.verticalHeader().hide()
        table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeToContents)
        table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        table.setSelectionBehavior(QAbstractItemView.SelectRows)
        table.setAlternatingRowColors(True)

        buttons = QDialogButtonBox()
        close_button = buttons.addButton(
            self.tr("Fermer"), QDialogButtonBox.RejectRole
        )
        close_button.setDefault(True)
        buttons.rejected.connect(self.reject)

        layout = QVBoxLayout(self)
        layout.addWidget(table)
        layout.addWidget(buttons)

    @staticmethod
    def _key_text(keys):
        """Nom des touches tel que le système l'affiche."""
        return QKeySequence(keys).toString(QKeySequence.NativeText)
