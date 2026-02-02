from PySide6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QCheckBox
from pyvistaqt import QtInteractor
import numpy as np

from core.parser import LammpsLoader
from engine.plotter import VisualizationEngine
from gui.controls import PlaybackController
from gui.console import ScriptingConsole
from analysis.clustering import AnalysisEngine

class PSVAPMainWindow(QMainWindow):
    """Fulfills SRS 1.2.1: Software Identification. [cite: 15, 27]"""
    def __init__(self, topo_path, traj_path):
        super().__init__()
        self.setWindowTitle("PSVAP - Particle Visualization")
        self.resize(1200, 900)

        self.loader = LammpsLoader(topo_path, traj_path)
        self._build_ui()
        self.engine = VisualizationEngine(self.plotter)
        
        pos, box, step = self.loader.get_frame_data(0)
        bonds = self.loader.get_bonds()
        self.engine.init_scene(pos, self.loader.atom_types, box, bonds)
        
        self.console.select_callback = self.handle_selection

    def _build_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)

        # 3D Area powered by PyVista. [cite: 89, 169]
        self.plotter = QtInteractor(self)
        layout.addWidget(self.plotter.interactor)

        # UI toggle for bond structures. [cite: 71, 83, 94]
        self.bond_toggle = QCheckBox("Show Bonds")
        self.bond_toggle.setChecked(True)
        self.bond_toggle.stateChanged.connect(self.on_bond_toggle)
        layout.addWidget(self.bond_toggle)

        # Playback control panel. [cite: 42, 90]
        self.playback = PlaybackController(self.loader.n_frames, self.on_frame_change)
        layout.addWidget(self.playback)

        # Query and Scripting interface. [cite: 33, 40, 91, 92]
        self.console = ScriptingConsole(self.run_plugin, self.handle_selection)
        layout.addWidget(self.console)

    def on_frame_change(self, value):
        pos, box, step = self.loader.get_frame_data(value)
        self.engine.update_mesh(pos)

    def on_bond_toggle(self, state):
        self.engine.set_bonds_visibility(state == 2)

    def handle_selection(self, query):
        """SRS 3.1.1: Advanced Selection query handling. [cite: 15, 32, 91]"""
        pos, _, _ = self.loader.get_frame_data(self.playback.slider.value())
        mask = AnalysisEngine.apply_boolean_selection(pos, self.loader.atom_types, query)
        self.engine.apply_selection_view(mask)
        self.console.log(f"Selected: {np.sum(mask)} atoms")

    def run_plugin(self): pass