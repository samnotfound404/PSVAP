from PySide6.QtWidgets import QWidget, QVBoxLayout, QTextEdit, QLineEdit, QPushButton, QLabel

class ScriptingConsole(QWidget):
    """The 'Python-First' interface for custom analysis and selection."""
    
    def __init__(self, run_callback, select_callback):
        super().__init__()
        self.run_callback = run_callback
        self.select_callback = select_callback
        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout(self)
        
        # Selection Console
        layout.addWidget(QLabel("Selection Query (e.g., Type==1 AND z>10):"))
        self.selection_input = QLineEdit()
        self.selection_input.returnPressed.connect(self._on_select)
        layout.addWidget(self.selection_input)
        
        # Script/Plugin Output
        layout.addWidget(QLabel("Plugin Output:"))
        self.output_area = QTextEdit()
        self.output_area.setReadOnly(True)
        layout.addWidget(self.output_area)
        
        self.btn_run_plugin = QPushButton("Load & Run Plugin (.py)")
        self.btn_run_plugin.clicked.connect(self.run_callback)
        layout.addWidget(self.btn_run_plugin)

    def _on_select(self):
        query = self.selection_input.text()
        self.select_callback(query)

    def log(self, message):
        self.output_area.append(message)