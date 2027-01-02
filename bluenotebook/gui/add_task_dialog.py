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

Boîte de dialogue de saisie d'une nouvelle tâche @@TODO."""

from PyQt5.QtWidgets import (
    QDialog,
    QDialogButtonBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QVBoxLayout,
)

from core.todo_manager import (
    TODO_TAG,
    AlreadyTaskError,
    build_task_line,
    has_task_text,
)


class AddTaskDialog(QDialog):
    """Saisie du texte d'une tâche, précédé de @@TODO."""

    VISIBLE_CHARACTERS = 50  # largeur du champ, sans limite de saisie

    def __init__(self, text="", parent=None):
        """
        :param text: texte déjà saisi, pour le retrouver après une erreur.
        """
        super().__init__(parent)
        self.setWindowTitle(self.tr("Ajouter une tâche @@TODO"))
        self.task_line = None  # ligne Markdown, disponible après validation

        self.text_field = QLineEdit(text)
        self.text_field.setMinimumWidth(
            self.text_field.fontMetrics().horizontalAdvance("x")
            * self.VISIBLE_CHARACTERS
        )
        self.text_field.textChanged.connect(self._update_ok_button)

        field_layout = QHBoxLayout()
        field_layout.addWidget(QLabel(TODO_TAG))
        field_layout.addWidget(self.text_field)

        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        self.ok_button = buttons.button(QDialogButtonBox.Ok)
        self.ok_button.setText(self.tr("Valider"))
        buttons.button(QDialogButtonBox.Cancel).setText(self.tr("Annuler"))
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)

        layout = QVBoxLayout(self)
        layout.addLayout(field_layout)
        layout.addWidget(buttons)

        self._update_ok_button()
        self.text_field.setFocus()

    def text(self):
        """Texte saisi, tel quel."""
        return self.text_field.text()

    def accept(self):
        """Prépare la tâche ; la boîte reste ouverte si le texte ne convient pas."""
        try:
            self.task_line = build_task_line(self.text())
        except AlreadyTaskError:
            QMessageBox.information(
                self,
                self.tr("Ajouter une tâche @@TODO"),
                self.tr(
                    "Le texte contient déjà @@TODO ou @@DONE. "
                    "Retirez ce tag pour ajouter la tâche."
                ),
            )
            return
        super().accept()

    def _update_ok_button(self):
        self.ok_button.setEnabled(has_task_text(self.text()))
