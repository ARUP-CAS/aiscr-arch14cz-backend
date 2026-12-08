from arch14cz_backend.controller.controller import Controller
from deposit.utils.fnc_files import (clear_temp_dir)

from PySide6 import (QtWidgets)
import sys

class Arch14CZMain(object):
	
	def __init__(self):
		
		app = QtWidgets.QApplication(sys.argv)
#		app.setStyle("Fusion")
		
		self.controller = Controller()
		
		app.exec()
	
	def __del__(self):
		
		clear_temp_dir(appdir = "arch14cz")
