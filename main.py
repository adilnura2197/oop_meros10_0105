class Shape:
    def __init__(self, name, color, border):
        self.name = name
        self.color = color
        self.border = border

    def area(self):
        print("Yuza aniqlanmagan")


class Circle(Shape):
    def __init__(self, name, color, border, radius, diameter):
        super().__init__(name, color, border)
        self.radius = radius
        self.diameter = diameter

    def area(self):
        super().area()

        pi = 3.14
        result = pi * self.radius ** 2

        print(f"Doira yuzi: {result}")


c1 = Circle("Doira", "Qizil", "Qora", 5, 10)

c1.area()
