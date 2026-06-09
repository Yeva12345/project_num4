import numpy as np

class OptimizationModule:
    @staticmethod
    def least_squares(file_bytes):
        lines = file_bytes.decode('utf-8').strip().split('\n')
        x_coords, y_coords = [], []
        for line in lines:
            if not line: continue
            parts = line.replace(',', ' ').split()
            if len(parts) >= 2:
                try:
                    x_coords.append(float(parts[0]))
                    y_coords.append(float(parts[1]))
                except ValueError:
                    pass
                    
        x = np.array(x_coords)
        y = np.array(y_coords)
        A = np.vstack([x, np.ones(len(x))]).T
        m, c = np.linalg.lstsq(A, y, rcond=None)[0]
        return {"slope": float(m), "intercept": float(c), "x": x.tolist(), "y": y.tolist()}

    @staticmethod
    def simplex_linear_programming(c, A, b):
        c = np.array(c, dtype=float)
        A = np.array(A, dtype=float)
        b = np.array(b, dtype=float)
        
        m, n = A.shape
        tableau = np.zeros((m + 1, n + m + 1))
        tableau[:m, :n] = A
        tableau[:m, n:n+m] = np.eye(m)
        tableau[:m, -1] = b
        tableau[-1, :n] = -c

        while np.any(tableau[-1, :-1] < 0):
            pivot_col = np.argmin(tableau[-1, :-1])
            ratios = []
            for i in range(m):
                val = tableau[i, pivot_col]
                if val > 0:
                    ratios.append(tableau[i, -1] / val)
                else:
                    ratios.append(float('inf'))
            
            pivot_row = np.argmin(ratios)
            if ratios[pivot_row] == float('inf'):
                return {"status": "unbounded"}
                
            pivot_val = tableau[pivot_row, pivot_col]
            tableau[pivot_row, :] /= pivot_val
            for i in range(m + 1):
                if i != pivot_row:
                    tableau[i, :] -= tableau[i, pivot_col] * tableau[pivot_row, :]

        xs = np.zeros(n)
        for i in range(n):
            col = tableau[:-1, i]
            if np.sum(col == 1) == 1 and np.sum(col == 0) == m - 1:
                row = np.where(col == 1)[0][0]
                xs[i] = tableau[row, -1]

        return {"status": "optimal", "x": xs.tolist(), "fun": float(tableau[-1, -1])}