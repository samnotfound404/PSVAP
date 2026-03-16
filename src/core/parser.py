import MDAnalysis as mda
import numpy as np
from scipy.spatial import cKDTree
import pathlib

class LammpsLoader:
    """
    Handles parsing of separate topology and trajectory files.
    Fulfills SRS 3.2.1: Trajectory and Topology Parsing.
    """
    
    def __init__(self, topo_path, traj_path):
        """
        Initialize loader. Handles both LAMMPS data files (.lammpstrj) and dump files.
        For data files: uses data file as topology, trajectory as frames.
        For dump files: uses dump file directly.
        """
        topo_path_obj = pathlib.Path(topo_path)
        traj_path_obj = pathlib.Path(traj_path)
        
        # Detect file format by reading header
        topo_is_data = self._is_lammps_data_file(str(topo_path))
        
        if topo_is_data:
            # LAMMPS data file + trajectory dump file
            # MDAnalysis expects: Universe(data_file, dump_file)
            self.u = mda.Universe(
                str(topo_path),        # topology file (LAMMPS data format)
                str(traj_path),        # trajectory file (LAMMPS dump format)
                topology_format="DATA",
                format="LAMMPSDUMP"
            )
        else:
            # Both are dump files
            self.u = mda.Universe(
                str(topo_path),
                str(traj_path),
                topology_format="LAMMPSDUMP",
                format="LAMMPSDUMP"
            )
        
        self.n_frames = len(self.u.trajectory)
        
        # SRS 3.3.1: SimulationData Object attributes
        try:
            self.atom_types = self.u.atoms.types.astype(int)
        except (AttributeError, ValueError):
            self.atom_types = np.zeros(len(self.u.atoms), dtype=int)

    def _is_lammps_data_file(self, path):
        """Check if file is a LAMMPS data file or dump file."""
        try:
            with open(path, 'r') as f:
                # Read first 5 lines
                for _ in range(5):
                    line = f.readline().strip()
                    # Data files have lines like "8000 atoms" or "3 atom types"
                    if "atoms" in line or "bonds" in line or "angles" in line or "dihedrals" in line:
                        return True
                    # Dump files start with "ITEM: "
                    if "ITEM:" in line:
                        return False
        except Exception:
            pass
        return False

    def get_frame_data(self, i):
        """Returns positions and box dimensions for the current frame."""
        ts = self.u.trajectory[i]
        self.u.atoms.pack_into_box() # SRS 1.3: Analytical Precision
        
        pos = self.u.atoms.positions.copy()
        box = ts.dimensions[:3]
        step = getattr(ts, "step", i)
        
        return pos, box, step

    def get_bonds(self, cutoff=1.8):
        """Constructs bonds using a KDTree (SRS 1.4: Clustering)."""
        self.u.trajectory[0]
        pos = self.u.atoms.positions
        tree = cKDTree(pos)
        pairs = list(tree.query_pairs(cutoff))
        
        if not pairs: return None
            
        bond_data = []
        for p in pairs:
            bond_data.extend([2, p[0], p[1]])
        return np.array(bond_data)