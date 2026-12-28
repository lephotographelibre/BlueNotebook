#!/usr/bin/env python3
"""Écran 1 : saisie du texte recherché et point d'entrée de l'application.

Usage : test_main_search.py [répertoire]   (défaut : $JOURNAL_DIRECTORY)
Traces : SEARCH_LOG=DEBUG (détail par fichier), INFO (défaut), WARNING
"""

import logging
import os
import sys
from pathlib import Path

from PyQt5.QtCore import PYQT_VERSION_STR, QT_VERSION_STR, Qt
from PyQt5.QtWidgets import (QApplication, QHBoxLayout, QLabel, QLineEdit,
                             QMessageBox, QPushButton, QVBoxLayout, QWidget)

from search_box import SearchBox
from search_engine import MATCH_ALL, SearchEngine

FIELD_LENGTH = 50
log = logging.getLogger("search.main")


class MainSearchWindow(QWidget):
    def __init__(self, engine):
        super().__init__()
        self.engine = engine
        self.search_box = None
        self.setWindowTitle("BlueNotebook - Recherche")

        layout = QVBoxLayout(self)
        row = QHBoxLayout()
        label = QLabel("&Rechercher:")
        self.query_edit = QLineEdit()
        self.query_edit.setMaxLength(FIELD_LENGTH)
        width = self.query_edit.fontMetrics().averageCharWidth() * FIELD_LENGTH
        self.query_edit.setMinimumWidth(width)
        label.setBuddy(self.query_edit)
        row.addWidget(label)
        row.addWidget(self.query_edit)
        layout.addLayout(row)

        buttons = QHBoxLayout()
        buttons.addStretch()      # pousse les boutons en bas à droite
        close_button = QPushButton("&Fermer")
        close_button.clicked.connect(QApplication.instance().quit)
        search_button = QPushButton("&Chercher")
        search_button.setDefault(True)
        search_button.clicked.connect(self.open_search)
        self.query_edit.returnPressed.connect(self.open_search)
        buttons.addWidget(close_button)
        buttons.addWidget(search_button)
        layout.addStretch()
        layout.addLayout(buttons)

    def open_search(self):
        query = self.query_edit.text() or MATCH_ALL
        log.info("écran 1 : ouverture de l'écran 2 avec %r", query)
        self.search_box = SearchBox(self.engine, query, self)
        self.search_box.setWindowModality(Qt.WindowModal)
        self.search_box.setAttribute(Qt.WA_DeleteOnClose)
        self.search_box.show()


def setup_logging():
    name = os.environ.get("SEARCH_LOG", "INFO").upper()
    logging.basicConfig(
        level=getattr(logging, name, logging.INFO),
        format="%(asctime)s %(levelname)-7s %(name)s: %(message)s")
    # Une erreur dans un slot Qt est tracée au lieu de passer inaperçue
    sys.excepthook = lambda *info: log.critical("erreur non gérée", exc_info=info)


def main():
    setup_logging()
    app = QApplication(sys.argv)
    args = app.arguments()[1:]    # sans les options propres à Qt
    directory = args[0] if args else os.environ.get("JOURNAL_DIRECTORY", "")

    log.info("Python %s, Qt %s, PyQt %s", sys.version.split()[0], QT_VERSION_STR, PYQT_VERSION_STR)
    log.info("code : %s", Path(__file__).resolve().parent)
    log.info("arguments=%s JOURNAL_DIRECTORY=%r -> répertoire=%r",
             args, os.environ.get("JOURNAL_DIRECTORY"), directory)

    if not directory or not Path(directory).expanduser().is_dir():
        log.error("répertoire introuvable : %r", directory)
        QMessageBox.critical(
            None, "Recherche",
            f"Répertoire introuvable : {directory or '(non défini)'}\n"
            "Passez-le en paramètre ou définissez JOURNAL_DIRECTORY.")
        return 1

    window = MainSearchWindow(SearchEngine(directory))
    window.show()
    return app.exec_()


if __name__ == "__main__":
    sys.exit(main())
