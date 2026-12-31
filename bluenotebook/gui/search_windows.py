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

Fenêtre de recherche plein texte dans le journal.

La fenêtre est masquée, et non détruite, à la fermeture : ses critères et ses
résultats sont conservés jusqu'à la recherche suivante."""

import time

from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QColor, QFontDatabase, QTextCharFormat, QTextCursor
from PyQt5.QtWidgets import (
    QAbstractItemView,
    QApplication,
    QCheckBox,
    QDialog,
    QGroupBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QPlainTextEdit,
    QPushButton,
    QSplitter,
    QTableWidget,
    QTableWidgetItem,
    QTextEdit,
    QVBoxLayout,
)

from core.search_engine import MATCH_ALL, SearchCriteria, find_matches, is_text_file

FIRST_MATCH_COLOR = "#008c00"
OTHER_MATCH_COLOR = "#e00000"
MAX_HIGHLIGHTS = 1000  # au-delà, le surlignage ralentirait l'aperçu


class SearchWindow(QDialog):
    """Saisie des critères, liste des résultats et aperçu du document sélectionné."""

    # Chemin du document à ouvrir dans BlueNotebook
    file_open_requested = pyqtSignal(str)

    def __init__(self, engine, parent=None):
        super().__init__(parent)
        self.engine = engine
        self.results = []
        self.criteria = SearchCriteria()  # critères de la dernière recherche

        self.setWindowTitle(self.tr("BlueNotebook - Recherche plein texte"))
        self.setWindowFlags(Qt.Window)
        self._build_ui()
        self._resize_to_screen(0.8)

    def _build_ui(self):
        layout = QVBoxLayout(self)

        label = QLabel(self.tr("&Rechercher :"))
        self.query_edit = QLineEdit()
        self.query_edit.setClearButtonEnabled(True)
        label.setBuddy(self.query_edit)
        layout.addWidget(label)
        layout.addWidget(self.query_edit)

        syntax_label = QLabel(
            self.tr(
                "Syntaxe : pain levain (les deux) · pain OU brioche · "
                '"pain au levain" · pain -levain'
            )
        )
        syntax_label.setWordWrap(True)
        layout.addWidget(syntax_label)

        self.search_button = QPushButton(self.tr("Re&chercher"))
        self.search_button.setDefault(True)  # Entrée lance la recherche
        self.search_button.clicked.connect(self.run_search)
        layout.addWidget(self.search_button)

        options = QGroupBox(self.tr("Paramètres de recherche :"))
        options_layout = QHBoxLayout(options)
        self.case_checkbox = QCheckBox(self.tr("Respecter &la casse"))
        self.accents_checkbox = QCheckBox(self.tr("Respecter les &accents"))
        options_layout.addWidget(self.case_checkbox)
        options_layout.addWidget(self.accents_checkbox)
        options_layout.addStretch()
        layout.addWidget(options)

        self.table = QTableWidget(0, 2)
        self.table.setHorizontalHeaderLabels([self.tr("Notes"), self.tr("Répertoire")])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.verticalHeader().setVisible(False)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setSelectionMode(QAbstractItemView.SingleSelection)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        # Couvre le clic et les flèches du clavier
        self.table.currentCellChanged.connect(lambda row, *_: self.show_file(row))
        self.table.cellDoubleClicked.connect(lambda *_: self.open_file())

        self.preview = QPlainTextEdit()
        self.preview.setReadOnly(True)
        self.preview.setFont(QFontDatabase.systemFont(QFontDatabase.FixedFont))
        self.preview.setStyleSheet(
            "QPlainTextEdit { background: white; color: black; }"
        )

        splitter = QSplitter(Qt.Vertical)
        splitter.addWidget(self.table)
        splitter.addWidget(self.preview)
        splitter.setSizes([400, 400])
        layout.addWidget(splitter, 1)

        bottom = QHBoxLayout()
        self.status_label = QLabel()
        bottom.addWidget(self.status_label)
        bottom.addStretch()
        close_button = QPushButton(self.tr("&Fermer"))
        close_button.setAutoDefault(False)
        close_button.clicked.connect(self.close)
        self.open_button = QPushButton(self.tr("&Ouvrir"))
        self.open_button.setAutoDefault(False)
        self.open_button.setEnabled(False)
        self.open_button.clicked.connect(self.open_file)
        bottom.addWidget(close_button)
        bottom.addWidget(self.open_button)
        layout.addLayout(bottom)

    def _resize_to_screen(self, ratio):
        screen = QApplication.primaryScreen().availableGeometry()
        self.resize(int(screen.width() * ratio), int(screen.height() * ratio))
        self.move(screen.center() - self.rect().center())

    def recall(self):
        """Affiche la fenêtre telle quelle, sans relancer de recherche."""
        if self.isMinimized():
            self.showNormal()
        self.show()
        self.raise_()
        self.activateWindow()
        self.query_edit.setFocus()
        self.query_edit.selectAll()

    def search(self, query):
        """Affiche la fenêtre et lance une nouvelle recherche sur `query`."""
        self.query_edit.setText(query)
        self.recall()
        self.run_search()

    def run_search(self):
        """Lance la recherche avec les critères affichés (champ vide = toutes les notes)."""
        self.criteria = SearchCriteria(
            query=self.query_edit.text() or MATCH_ALL,
            match_case=self.case_checkbox.isChecked(),
            match_accents=self.accents_checkbox.isChecked(),
        )
        self.status_label.setText(self.tr("Recherche en cours..."))
        self.status_label.repaint()

        QApplication.setOverrideCursor(Qt.WaitCursor)
        try:
            self.results = self.engine.search(self.criteria)
        finally:
            QApplication.restoreOverrideCursor()

        self._fill_table()
        message = self.tr("{count} document(s) trouvé(s) à {time}")
        message = message.format(
            count=len(self.results), time=time.strftime("%H:%M:%S")
        )
        self.status_label.setText(message)

    def _fill_table(self):
        self.table.blockSignals(True)
        self.table.setRowCount(0)
        self.table.setRowCount(len(self.results))
        for row, result in enumerate(self.results):
            for column, text in enumerate((result.name, result.directory)):
                item = QTableWidgetItem(text)
                item.setToolTip(str(result.path))
                self.table.setItem(row, column, item)
        self.table.blockSignals(False)

        self.open_button.setEnabled(bool(self.results))
        self._show_text("")
        if self.results:
            self.table.setCurrentCell(0, 0)

    def show_file(self, row):
        """Affiche l'aperçu du document de la ligne `row`."""
        if not 0 <= row < len(self.results):
            return
        path = self.results[row].path
        if not is_text_file(path):
            message = self.tr(
                "Aperçu non disponible pour {filename}.\n"
                "Double-cliquez sur la ligne pour ouvrir le document."
            )
            self._show_text(message.format(filename=path.name))
            return
        try:
            text = self.engine.read(path)
        except OSError as error:
            message = self.tr("Lecture impossible : {error}")
            self._show_text(message.format(error=str(error)))
            return
        self._show_text(text)
        self._highlight(text)

    def _show_text(self, text):
        self.preview.setExtraSelections([])
        self.preview.setPlainText(text)

    def _highlight(self, text):
        """Surligne les occurrences et défile jusqu'à la première."""
        selections = []
        index = position = 0
        for start, end in find_matches(text, self.criteria)[:MAX_HIGHLIGHTS]:
            # Qt compte en unités UTF-16 : un emoji vaut 2 positions, pas 1
            begin = position + len(text[index:start].encode("utf-16-le")) // 2
            position = begin + len(text[start:end].encode("utf-16-le")) // 2
            index = end

            color = OTHER_MATCH_COLOR if selections else FIRST_MATCH_COLOR
            selection = QTextEdit.ExtraSelection()
            text_format = QTextCharFormat()
            text_format.setBackground(QColor(color))
            text_format.setForeground(QColor("white"))
            selection.format = text_format
            cursor = QTextCursor(self.preview.document())
            cursor.setPosition(begin)
            cursor.setPosition(position, QTextCursor.KeepAnchor)
            selection.cursor = cursor
            selections.append(selection)
        self.preview.setExtraSelections(selections)

        if selections:
            cursor = QTextCursor(selections[0].cursor)
            cursor.setPosition(cursor.selectionStart())
            self.preview.setTextCursor(cursor)
            self.preview.centerCursor()

    def open_file(self):
        """Ferme la fenêtre et demande l'ouverture du document sélectionné."""
        row = self.table.currentRow()
        if 0 <= row < len(self.results):
            self.close()
            self.file_open_requested.emit(str(self.results[row].path))
