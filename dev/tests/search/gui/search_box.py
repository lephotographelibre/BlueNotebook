"""Écran 2 : fenêtre de recherche plein texte."""

import logging
import time

from PyQt5.QtCore import QEventLoop, Qt, QUrl
from PyQt5.QtGui import (QColor, QDesktopServices, QFontDatabase, QTextCharFormat,
                         QTextCursor)
from PyQt5.QtWidgets import (QAbstractItemView, QApplication, QDialog, QGroupBox,
                             QHBoxLayout, QHeaderView, QLabel, QLineEdit,
                             QPlainTextEdit, QPushButton, QRadioButton, QSplitter,
                             QTableWidget, QTableWidgetItem, QTextEdit, QVBoxLayout)

from search_engine import MATCH_ALL, find_matches

FIRST_MATCH_COLOR = "#008c00"
OTHER_MATCH_COLOR = "#e00000"
log = logging.getLogger("search.gui")


class SearchBox(QDialog):
    def __init__(self, engine, query=MATCH_ALL, parent=None):
        super().__init__(parent)
        self.engine = engine
        self.results = []
        self._query = MATCH_ALL   # critères de la dernière recherche lancée
        self._exact = False

        self.setWindowTitle("BlueNotebook - Recherche plein texte")
        self.setWindowFlags(Qt.Window)
        self._build_ui()
        self._resize_to_screen(0.8)

        self.query_edit.setText(query)
        self.run_search()

    def _build_ui(self):
        layout = QVBoxLayout(self)

        label = QLabel("&Rechercher:")
        self.query_edit = QLineEdit()
        label.setBuddy(self.query_edit)
        layout.addWidget(label)
        layout.addWidget(self.query_edit)

        self.search_button = QPushButton("Re&chercher")
        self.search_button.setDefault(True)   # Entrée lance la recherche
        self.search_button.clicked.connect(self.run_search)
        layout.addWidget(self.search_button)

        options = QGroupBox("Paramètre de recherche:")
        options_layout = QVBoxLayout(options)
        self.exact_radio = QRadioButton("&Exact")
        self.ignore_case_radio = QRadioButton("&Ignorer la casse")
        self.ignore_case_radio.setChecked(True)
        options_layout.addWidget(self.exact_radio)
        options_layout.addWidget(self.ignore_case_radio)
        layout.addWidget(options)

        self.table = QTableWidget(0, 2)
        self.table.setHorizontalHeaderLabels(["Notes", "Répertoire"])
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
        self.preview.setStyleSheet("QPlainTextEdit { background: white; color: black; }")

        splitter = QSplitter(Qt.Vertical)
        splitter.addWidget(self.table)
        splitter.addWidget(self.preview)
        splitter.setSizes([400, 400])
        layout.addWidget(splitter, 1)

        bottom = QHBoxLayout()
        self.status_label = QLabel()
        bottom.addWidget(self.status_label)
        bottom.addStretch()
        close_button = QPushButton("&Fermer")
        close_button.setAutoDefault(False)
        close_button.clicked.connect(self.reject)
        self.open_button = QPushButton("&Ouvrir")
        self.open_button.setAutoDefault(False)
        self.open_button.clicked.connect(self.open_file)
        bottom.addWidget(close_button)
        bottom.addWidget(self.open_button)
        layout.addLayout(bottom)

    def _resize_to_screen(self, ratio):
        screen = QApplication.primaryScreen().availableGeometry()
        self.resize(int(screen.width() * ratio), int(screen.height() * ratio))
        self.move(screen.center() - self.rect().center())

    def run_search(self):
        self._query = self.query_edit.text() or MATCH_ALL
        self._exact = self.exact_radio.isChecked()
        log.info("écran 2 : lancement, saisie=%r exact=%s", self.query_edit.text(), self._exact)
        self.status_label.setText("Recherche en cours...")
        QApplication.processEvents(QEventLoop.ExcludeUserInputEvents)

        QApplication.setOverrideCursor(Qt.WaitCursor)
        try:
            self.results = self.engine.search(self._query, self._exact)
        finally:
            QApplication.restoreOverrideCursor()

        self.table.blockSignals(True)
        self.table.setRowCount(0)
        self.table.setRowCount(len(self.results))
        for row, result in enumerate(self.results):
            for column, text in enumerate((result.name, result.directory)):
                item = QTableWidgetItem(text)
                item.setToolTip(str(result.path))
                self.table.setItem(row, column, item)
        self.table.blockSignals(False)

        self.status_label.setText(f"{len(self.results)} note(s) trouvée(s) "
                                  f"à {time.strftime('%H:%M:%S')}")
        self.open_button.setEnabled(bool(self.results))
        self.preview.clear()
        self.preview.setExtraSelections([])
        if self.results:
            self.table.setCurrentCell(0, 0)
        log.info("écran 2 : %d ligne(s) dans le tableau", self.table.rowCount())

    def show_file(self, row):
        if not 0 <= row < len(self.results):
            return
        log.debug("aperçu : ligne %d, %s", row, self.results[row].path)
        try:
            text = self.engine.read(self.results[row].path)
        except OSError as error:
            log.warning("aperçu impossible : %s", error)
            self.preview.setPlainText(f"Lecture impossible : {error}")
            self.preview.setExtraSelections([])
            return
        self.preview.setPlainText(text)
        self._highlight(text)

    def _highlight(self, text):
        # Qt compte en unités UTF-16 : un emoji vaut 2 positions, pas 1
        def qt_position(index):
            return len(text[:index].encode("utf-16-le")) // 2

        selections = []
        for number, (start, end) in enumerate(find_matches(text, self._query, self._exact)):
            selection = QTextEdit.ExtraSelection()
            fmt = QTextCharFormat()
            fmt.setBackground(QColor(FIRST_MATCH_COLOR if number == 0 else OTHER_MATCH_COLOR))
            fmt.setForeground(QColor("white"))
            selection.format = fmt
            cursor = QTextCursor(self.preview.document())
            cursor.setPosition(qt_position(start))
            cursor.setPosition(qt_position(end), QTextCursor.KeepAnchor)
            selection.cursor = cursor
            selections.append(selection)
        self.preview.setExtraSelections(selections)

        if selections:  # défile jusqu'à la première occurrence
            cursor = QTextCursor(selections[0].cursor)
            cursor.setPosition(cursor.selectionStart())
            self.preview.setTextCursor(cursor)
            self.preview.centerCursor()

    def open_file(self):
        """Ouvre la note avec l'application par défaut du système."""
        row = self.table.currentRow()
        if 0 <= row < len(self.results):
            QDesktopServices.openUrl(QUrl.fromLocalFile(str(self.results[row].path)))
