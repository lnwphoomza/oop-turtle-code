import turtle
import random

class Shape:
    def __init__(self, orientation, location, color, border_size):
        self.orientation = orientation
        self.location = location
        self.color = color
        self.border_size = border_size

    def apply_style(self):
        turtle.penup()
        turtle.goto(self.location[0], self.location[1])
        turtle.setheading(self.orientation)
        turtle.color(self.color)
        turtle.pensize(self.border_size)
        turtle.pendown()

class Polygon(Shape):
    def __init__(self, num_sides, size, orientation, location, color, border_size):
        super().__init__(orientation, location, color, border_size)
        self.num_sides = num_sides
        self.size = size

    def draw(self):
        self.apply_style()
        for _ in range(self.num_sides):
            turtle.forward(self.size)
            turtle.left(360 / self.num_sides)
        turtle.penup()

class Rectangle(Shape):
    def __init__(self, width, height, orientation, location, color, border_size):
        super().__init__(orientation, location, color, border_size)
        self.width = width
        self.height = height

    def draw(self):
        self.apply_style()
        for _ in range(2):
            turtle.forward(self.width)
            turtle.left(90)
            turtle.forward(self.height)
            turtle.left(90)
        turtle.penup()

def random_color():
    return (random.randint(0, 255),
            random.randint(0, 255),
            random.randint(0, 255))

def random_location():
    return [random.randint(-300, 300), random.randint(-200, 200)]

class ArtGenerator:
    def __init__(self):
        turtle.speed(0)
        turtle.bgcolor("black")
        turtle.tracer(0)
        turtle.colormode(255)

    def nested_polygon(self, sides):
        for _ in range(20):
            size = random.randint(80, 150)
            orientation = random.randint(0, 360)
            location = random_location()
            color = random_color()
            border = random.randint(2, 8)

            Polygon(sides, size, orientation, location, color, border).draw()

            size2 = size * 0.6
            offset = size * 0.2
            turtle.goto(location[0], location[1])
            turtle.setheading(orientation)
            turtle.forward(offset)
            turtle.left(90)
            turtle.forward(offset)
            location2 = list(turtle.pos())
            Polygon(sides, size2, orientation, location2, color, border).draw()

            size3 = size2 * 0.6
            offset2 = size2 * 0.2
            turtle.goto(location2[0], location2[1])
            turtle.setheading(orientation)
            turtle.forward(offset2)
            turtle.left(90)
            turtle.forward(offset2)
            location3 = list(turtle.pos())
            Polygon(sides, size3, orientation, location3, color, border).draw()

    def nested_rectangle(self):
        for _ in range(20):
            width = random.randint(120, 200)
            height = random.randint(80, 150)
            orientation = random.randint(0, 360)
            location = random_location()
            color = random_color()
            border = random.randint(2, 8)

            Rectangle(width, height, orientation, location, color, border).draw()

            w2, h2 = width * 0.6, height * 0.6
            ox = width * 0.2
            oy = height * 0.2

            turtle.goto(location)
            turtle.setheading(orientation)
            turtle.forward(ox)
            turtle.left(90)
            turtle.forward(oy)
            turtle.right(90)
            location2 = [turtle.xcor(), turtle.ycor()]
            Rectangle(w2, h2, orientation, location2, color, border).draw()

            w3, h3 = w2 * 0.6, h2 * 0.6
            ox2 = w2 * 0.2
            oy2 = h2 * 0.2

            turtle.goto(location2)
            turtle.setheading(orientation)
            turtle.forward(ox2)
            turtle.left(90)
            turtle.forward(oy2)
            turtle.right(90)
            location3 = [turtle.xcor(), turtle.ycor()]
            Rectangle(w3, h3, orientation, location3, color, border).draw()

    def draw_random_triangles(self):
        for _ in range(20):
            Polygon(3,
                    random.randint(40, 150),
                    random.randint(0, 360),
                    random_location(),
                    random_color(),
                    random.randint(1, 10)).draw()

    def draw_random_rectangles(self):
        for _ in range(20):
            Rectangle(random.randint(50, 200),
                      random.randint(30, 150),
                      random.randint(0, 360),
                      random_location(),
                      random_color(),
                      random.randint(1, 10)).draw()

    def draw_random_pentagons(self):
        for _ in range(20):
            Polygon(5,
                    random.randint(40, 150),
                    random.randint(0, 360),
                    random_location(),
                    random_color(),
                    random.randint(1, 10)).draw()

    def run(self, art):
        if art == 1:
            self.draw_random_triangles()
        elif art == 2:
            self.draw_random_rectangles()
        elif art == 3:
            self.draw_random_pentagons()
        elif art == 4:
            self.draw_random_triangles()
            self.draw_random_rectangles()
            self.draw_random_pentagons()
        elif art == 5:
            self.nested_polygon(3)
        elif art == 6:
            self.nested_rectangle()
        elif art == 7:
            self.nested_polygon(5)
        elif art == 8:
            self.nested_polygon(3)
            self.nested_rectangle()
            self.nested_polygon(5)
        elif art == 9:
            self.draw_random_triangles()
            self.draw_random_rectangles()
            self.draw_random_pentagons()
            self.nested_polygon(3)
            self.nested_rectangle()
            self.nested_polygon(5)

        turtle.update()
        turtle.done()

art = int(input("Which art do you want to generate? Enter 1-9: "))
ArtGenerator().run(art)
