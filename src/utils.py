# Logging, file helpers, and constants
import os

def ensure_dir(path):
    if not os.path.exists(path):
        os.makedirs(path)

def export_media(plotter, filename, mode="png"):
    """Renders specific frames or trajectories to files."""
    if mode == "png":
        plotter.screenshot(filename)
    elif mode == "mp4":
        # PyVista uses moviepy or cv2 for mp4 export
        plotter.open_movie(filename)
        # Note: requires plotter.write_frame() in the main loop