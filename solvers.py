import math

class MathSolvers:
    @staticmethod
    def arithmetic(operation, a, b):
        if operation == 'add': return a + b
        if operation == 'subtract': return a - b
        if operation == 'multiply': return a * b
        if operation == 'divide': return a / b if b != 0 else float('nan')
        return None

    @staticmethod
    def solve_linear(a, b):
        if a == 0:
            return "No solution" if b != 0 else "Infinite solutions"
        return [-b / a]

    @staticmethod
    def solve_quadratic(a, b, c):
        if a == 0:
            res = MathSolvers.solve_linear(b, c)
            return res if isinstance(res, list) else []
            
        discriminant = b**2 - 4*a*c
        if discriminant > 0:
            x1 = (-b + math.sqrt(discriminant)) / (2*a)
            x2 = (-b - math.sqrt(discriminant)) / (2*a)
            return [x1, x2]
        elif discriminant == 0:
            return [-b / (2*a)]
        else:
            return []