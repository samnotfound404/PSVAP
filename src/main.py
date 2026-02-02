import sys
import os
from pathlib import Path
from PySide6.QtWidgets import QApplication
from gui.main_window import PSVAPMainWindow

def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion") # SRS 4.2: User-Centric Interface

    # Get default file paths from workspace root
    workspace_root = Path(__file__).parent.parent.parent  # PSVAP parent
    topo = str(workspace_root / "amyloid_topo.lammpstrj")
    traj = str(workspace_root / "amyloid_trj.lammpstrj")
    
    # User identifies trajectory and topology files (SRS 3.1.3)
    if os.path.exists(topo) and os.path.exists(traj):
        try:
            window = PSVAPMainWindow(topo, traj)
            window.show()
            sys.exit(app.exec())
        except Exception as e:
            print(f"Error loading files: {e}")
            import traceback
            traceback.print_exc()
    else:
        print(f"Default files not found. Expected:")
        print(f"  {topo}")
        print(f"  {traj}")

if __name__ == "__main__":
    main()