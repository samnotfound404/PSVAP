import numpy as np
from scipy.spatial import cKDTree

class AnalysisEngine:
    """
    Handles spatial analysis and logic evaluation.
    Fulfills SRS 3.3.3: Analysis Engine Object[cite: 135].
    """
    
    @staticmethod
    def apply_boolean_selection(pos, atom_types, query_string):
        """
        Evaluates boolean logic strings. 
        Supports 'AND', 'OR', 'NOT' by converting them to NumPy logical functions.
        Fulfills SRS 1.2.2: Advanced Selection[cite: 32].
        """
        # Expose variables for the query [cite: 191]
        x, y, z = pos[:, 0], pos[:, 1], pos[:, 2]
        Type = atom_types
        
        # We use a safer approach: Replace words with symbols and 
        # ensure Python's eval treats them as bitwise on NumPy arrays.
        # We must wrap the components in parentheses.
        query = query_string.replace("AND", ") & (").replace("OR", ") | (").replace("NOT", "~(")
        
        # Add outer parentheses to ensure the whole string is a valid block
        query = f"({query})"
        
        # Remove any resulting empty parentheses () from bad replacements
        query = query.replace("()", "")

        local_vars = {
            "x": x, "y": y, "z": z, "Type": Type, "np": np
        }
        
        try:
            # Evaluate using the local coordinate context [cite: 165]
            mask = eval(query, {"__builtins__": {}}, local_vars)
            
            if isinstance(mask, np.ndarray):
                return mask.astype(bool)
            return np.ones(len(pos), dtype=bool)
            
        except Exception as e:
            # Log error to console without crashing the app [cite: 114]
            print(f"Selection Query Error: {e}")
            return np.ones(len(pos), dtype=bool)

    @staticmethod
    def find_clusters(pos, cutoff=1.8):
        """Identifies particle clusters based on spatial proximity[cite: 44]."""
        if pos.size == 0:
            return np.array([])
            
        tree = cKDTree(pos)
        pairs = tree.query_pairs(cutoff)
        
        n_particles = len(pos)
        parent = list(range(n_particles))

        def find(i):
            if parent[i] == i:
                return i
            parent[i] = find(parent[i])
            return parent[i]

        def union(i, j):
            root_i = find(i)
            root_j = find(j)
            if root_i != root_j:
                parent[root_i] = root_j

        for i, j in pairs:
            union(i, j)
            
        return np.array([find(i) for i in range(n_particles)])