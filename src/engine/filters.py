import pyvista as pv

class ViewportFilters:
    """Applies PyVista filters to the active viewport[cite: 130]."""
    
    @staticmethod
    def apply_clip_box(polydata, bounds):
        """Focuses rendering on a specific sub-region[cite: 185, 186]."""
        return polydata.clip_box(bounds=bounds, invert=False)

    @staticmethod
    def apply_threshold(polydata, min_val, max_val, scalars):
        """Filters particles by scalar values (e.g., coordinate or type)[cite: 179, 182]."""
        return polydata.threshold([min_val, max_val], scalars=scalars)