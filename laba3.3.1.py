import math
class Figure:
    def dimention(self):
        return 2
    def perimetr(self):
        return None
    def square(self):
        return None
    def squareSurface(self):
        return None
    def squareBase(self):
        return None
    def height(self):
        return None
    def volume(self):
        if self.dimention() == 2:
            return self.square()
        return None
class Rectangle(Figure):
    def __init__(self, a, b):
        self.a = a
        self.b = b
    def square(self):
        return self.a * self.b
    def perimetr(self):
        return 2 * (self.a + self.b)
    def volume(self):
        return self.square()
class Triangle(Figure):
    def __init__(self, a, b, c):
        self.a, self.b, self.c = a, b, c
    def perimetr(self):
        return self.a + self.b + self.c
    def square(self):
        p = self.perimetr() / 2
        value = p * (p - self.a) * (p - self.b) * (p - self.c)
        if value <= 0:
            return None
        return math.sqrt(value)
class Trapeze(Figure):
    def __init__(self, a, b, c, d):
        self.a, self.b, self.c, self.d = a, b, c, d
    def perimetr(self):
        return self.a + self.b + self.c + self.d
    def square(self):
        p = self.perimetr() / 2
        value = (p - self.a) * (p - self.b) * (p - self.c) * (p - self.d)
        if value <= 0:
            return None
        return math.sqrt(value)
class Parallelogram(Figure):
    def __init__(self, a, b, h):
        self.a, self.b, self.h = a, b, h
    def perimetr(self):
        return 2 * (self.a + self.b)
    def square(self):
        return self.a * self.h
class Circle(Figure):
    def __init__(self, r):
        self.r = r
    def perimetr(self):
        return 2 * math.pi * self.r
    def square(self):
        return math.pi * self.r**2
class Ball(Circle):
    def dimention(self):
        return 3
    def squareSurface(self):
        return 4 * math.pi * self.r**2
    def volume(self):
        return (4 / 3) * math.pi * self.r**3
class Cone(Circle):
    def __init__(self, r, h):
        super().__init__(r)
        self.h = h
    def dimention(self):
        return 3
    def squareBase(self):
        return super().square()
    def squareSurface(self):
        l = math.sqrt(self.r**2 + self.h**2)
        return math.pi * self.r * l
    def volume(self):
        return (1 / 3) * math.pi * self.r**2 * self.h
class TriangularPyramid(Triangle):
    def __init__(self, a, h):
        super().__init__(a, a, a)
        self.h = h
    def dimention(self):
        return 3
    def squareBase(self):
        return super().square()
    def volume(self):
        base = self.squareBase()
        if base is None:
            return None
        return (1 / 3) * base * self.h
class QuadrangularPyramid(Rectangle):
    def __init__(self, a, b, h):
        super().__init__(a, b)
        self.h = h
    def dimention(self):
        return 3
    def squareBase(self):
        return super().square()
    def volume(self):
        return (1 / 3) * self.squareBase() * self.h
class RectangularParallelepiped(Rectangle):
    def __init__(self, a, b, c):
        super().__init__(a, b)
        self.c = c
    def dimention(self):
        return 3
    def squareSurface(self):
        return 2 * (self.a * self.b + self.a * self.c + self.b * self.c)
    def volume(self):
        return self.a * self.b * self.c
class TriangularPrism(Triangle):
    def __init__(self, a, b, c, h):
        super().__init__(a, b, c)
        self.h = h
    def dimention(self):
        return 3
    def squareBase(self):
        return super().square()
    def volume(self):
        base = self.squareBase()
        if base is None:
            return None
        return base * self.h
def create_figure(line):
    try:
        parts = line.split()
        name = parts[0]
        params = list(map(float, parts[1:]))
        if name == "Rectangle":
            return Rectangle(*params)
        elif name == "Triangle":
            return Triangle(*params)
        elif name == "Trapeze":
            return Trapeze(*params)
        elif name == "Parallelogram":
            return Parallelogram(*params)
        elif name == "Circle":
            return Circle(*params)
        elif name == "Ball":
            return Ball(*params)
        elif name == "Cone":
            return Cone(*params)
        elif name == "TriangularPyramid":
            return TriangularPyramid(*params)
        elif name == "QuadrangularPyramid":
            return QuadrangularPyramid(*params)
        elif name == "RectangularParallelepiped":
            return RectangularParallelepiped(*params)
        elif name == "TriangularPrism":
            return TriangularPrism(*params)
    except:
        return None
    return None
files = [
    "input01 (2).txt",
    "input02 (1).txt",
    "input03 (1).txt"
]
for filename in files:
    with open(filename, encoding="utf-8") as f:
        max_volume = 0
        max_figure = None
        for line in f:
            parts = line.split()
            if not parts:
                continue
            fig = create_figure(line)
            if fig is None:
                continue
            vol = fig.volume()
            if vol is not None and vol > max_volume:
                max_volume = vol
                max_figure = fig
        print("Файл:", filename)
        print("Максимум:", max_volume)
        if max_figure:
            print("Фігура:", type(max_figure).__name__)
        print()