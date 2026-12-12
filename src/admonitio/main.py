import argparse
import sys

from PySide6.QtWidgets import QApplication

from admonitio.window import MainWindow

# ARGUMENTS
parser = argparse.ArgumentParser(prog="Admonitio", description="Focus Reminder")
parser.add_argument("--debug", action="store_true", help="Enable debug mode")
args = parser.parse_args()

# APP INITIALIZATION
app = QApplication(sys.argv)
app.setQuitOnLastWindowClosed(False)
window = MainWindow(debug=args.debug)
window.show()

sys.exit(app.exec())
