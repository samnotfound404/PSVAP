import pyvista as pv
import colorcet as cc
import numpy as np

class VisualizationEngine:
    """
    Core rendering engine using PyVista. [cite: 51, 125, 169]
    Fulfills SRS 3.3.2: Visualization Engine. [cite: 15]
    """
    
    def __init__(self, qt_interactor):
        self.plotter = qt_interactor
        self.cloud = None
        self.actor = None
        self.bond_mesh = None
        self.bond_actor = None

    def init_scene(self, pos, atom_types, box, bond_data=None):
        """Initializes atoms, simulation box, and bonds in the viewport. [cite: 44, 89]"""
        self.cloud = pv.PolyData(pos)
        self.cloud["type"] = atom_types
        
        # Render particles as spheres. [cite: 44, 71, 128]
        self.actor = self.plotter.add_mesh(
            self.cloud, render_points_as_spheres=True, 
            point_size=8, scalars="type", cmap=cc.m_glasbey,
            categories=True, name="atoms"
        )

        # Draw line meshes for connectivity. [cite: 44, 129]
        if bond_data is not None:
            self.bond_mesh = pv.PolyData(pos)
            self.bond_mesh.lines = bond_data
            self.bond_actor = self.plotter.add_mesh(
                self.bond_mesh, color="gray", line_width=1, 
                name="bonds"
            )

        # Bounding wireframe for the simulation box. [cite: 41, 134]
        self.plotter.add_mesh(
            pv.Box(bounds=(0, box[0], 0, box[1], 0, box[2])),
            style="wireframe", color="white", name="box"
        )
        self.plotter.set_background("black")
        self.plotter.reset_camera()

    def update_mesh(self, pos):
        """Updates frame data during playback. [cite: 42, 69, 124, 132]"""
        if self.cloud:
            self.cloud.points = pos
        if self.bond_mesh:
            self.bond_mesh.points = pos
        self.plotter.render()

    def set_bonds_visibility(self, visible):
        """Toggles rendering of bond structures. [cite: 71, 83]"""
        if self.bond_actor:
            self.bond_actor.SetVisibility(visible)
            self.plotter.render()
            
    def apply_selection_view(self, mask):
        """Updates visibility based on Boolean Selection queries. [cite: 32, 44, 70, 91, 133]"""
        if self.cloud is None: return
        indices = np.where(mask)[0]
        selected_mesh = self.cloud.extract_points(indices)
        selected_mesh["type"] = self.cloud["type"][indices]
        
        self.actor = self.plotter.add_mesh(
            selected_mesh, name="atoms", render_points_as_spheres=True,
            point_size=8, scalars="type", cmap=cc.m_glasbey, categories=True
        )
        self.plotter.render()