import turtle
import time

# Setup screen
wn = turtle.Screen()
wn.title("Analog Clock")
wn.bgcolor("black")
wn.setup(width=600, height=600)
wn.tracer(0)  # Disables automatic animation for smooth updates

# Clock turtle
clock = turtle.Turtle()
clock.hideturtle()
clock.speed(0)

# Continent coordinates (lon, lat) for world map
CONTINENTS = [
    # North America
    [(-165, 65), (-140, 70), (-120, 70), (-95, 75), (-80, 65), (-60, 50), (-70, 45), (-75, 35),
     (-80, 25), (-90, 30), (-97, 26), (-105, 20), (-90, 15), (-80, 8), (-85, 12), (-100, 18),
     (-105, 25), (-115, 30), (-124, 38), (-125, 48), (-135, 57), (-150, 60), (-165, 65)],
    # Greenland
    [(-55, 60), (-40, 60), (-20, 75), (-30, 82), (-50, 82), (-60, 76), (-55, 60)],
    # South America
    [(-77, 8), (-70, 12), (-60, 10), (-50, 0), (-35, -5), (-38, -15), (-50, -30), (-60, -40),
     (-65, -55), (-75, -50), (-73, -40), (-70, -20), (-80, -5), (-77, 8)],
    # Eurasia
    [(-10, 36), (0, 40), (5, 44), (10, 55), (15, 56), (10, 60), (20, 70), (28, 71), (40, 68),
     (60, 70), (80, 72), (100, 76), (120, 74), (140, 72), (170, 65), (160, 55), (140, 50),
     (130, 42), (120, 38), (120, 30), (110, 20), (105, 10), (100, 15), (90, 22), (80, 15),
     (77, 8), (70, 22), (60, 25), (50, 26), (45, 15), (35, 30), (28, 41), (15, 40), (0, 36), (-10, 36)],
    # Great Britain
    [(-5, 50), (0, 58), (-5, 58), (-10, 54), (-5, 50)],
    # Japan
    [(130, 32), (140, 36), (142, 44), (140, 40), (130, 32)],
    # Africa
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (25, 32), (32, 31), (43, 12), (51, 10),
     (40, -5), (35, -20), (30, -30), (20, -34), (15, -25), (12, -5), (5, 5), (0, 5), (-15, 10), (-17, 15)],
    # Madagascar
    [(44, -12), (50, -15), (48, -25), (44, -25), (44, -12)],
    # Australia
    [(115, -22), (130, -12), (136, -12), (142, -10), (148, -20), (153, -28), (150, -37),
     (140, -38), (130, -32), (115, -34), (113, -25), (115, -22)],
    # New Zealand
    [(166, -46), (174, -41), (178, -37), (174, -35), (166, -46)],
    # Antarctica
    [(-160, -75), (-120, -72), (-60, -68), (0, -70), (60, -68), (120, -66), (160, -70), (175, -75),
     (175, -82), (-160, -82), (-160, -75)]
]

def draw_world_map():
    # Central globe background circle
    clock.setheading(0)
    clock.penup()
    clock.goto(0, -105)
    clock.pendown()
    clock.color("#1a2230", "#0c131d")  # Dark ocean
    clock.pensize(1)
    clock.begin_fill()
    clock.circle(105)
    clock.end_fill()
    clock.penup()

    # Draw grid / graticule lines (latitude & longitude)
    clock.color("#1e2d40")
    clock.pensize(1)
    # Equator & Prime Meridian
    clock.goto(-105, 0)
    clock.pendown()
    clock.goto(105, 0)
    clock.penup()
    clock.goto(0, -105)
    clock.pendown()
    clock.goto(0, 105)
    clock.penup()

    # Latitudes (±35, ±70)
    for lat_y in [35, -35, 70, -70]:
        r_x = (105**2 - lat_y**2)**0.5
        clock.goto(-r_x, lat_y)
        clock.pendown()
        clock.goto(r_x, lat_y)
        clock.penup()

    # Longitudes curves
    for lon_scale in [0.33, 0.66]:
        clock.penup()
        for side in [-1, 1]:
            pts = []
            for deg in range(-90, 91, 10):
                rad = deg * 3.14159 / 180
                y = 105 * (deg / 90) * 0.95
                x = side * lon_scale * (105**2 - y**2)**0.5
                pts.append((x, y))
            clock.goto(pts[0])
            clock.pendown()
            for pt in pts[1:]:
                clock.goto(pt)
            clock.penup()

    # Draw Continents
    clock.color("orange", "#2e2316")  # Orange outlines with warm earth fill
    clock.pensize(1)
    for continent in CONTINENTS:
        first = True
        clock.begin_fill()
        for lon, lat in continent:
            x = lon * 0.58
            y = lat * 0.95
            if first:
                clock.penup()
                clock.goto(x, y)
                clock.pendown()
                first = False
            else:
                clock.goto(x, y)
        clock.end_fill()
        clock.penup()

    # Inner globe border ring
    clock.setheading(0)
    clock.goto(0, -105)
    clock.pendown()
    clock.color("white")
    clock.pensize(2)
    clock.circle(105)
    clock.penup()

def draw_hand(angle, length, color, width):
    clock.penup()
    clock.goto(0, 0)
    clock.color(color)
    clock.pensize(width)
    clock.setheading(90 - angle)
    clock.pendown()
    clock.forward(length)
    clock.penup()

def draw_clock():
    clock.clear()
    
    # Draw centered outer clock face
    clock.setheading(0)
    clock.penup()
    clock.goto(0, -200)
    clock.pendown()
    clock.color("white")
    clock.pensize(3)
    clock.circle(200)
    clock.penup()

    # Draw central world map globe
    draw_world_map()

    # Draw tick marks (lines)
    for i in range(60):
        clock.penup()
        clock.goto(0, 0)
        clock.setheading(90 - i * 6)
        if i % 5 == 0:
            # Hour mark (longer and thicker line - Orange)
            clock.forward(175)
            clock.pendown()
            clock.pensize(4)
            clock.color("orange")
            clock.forward(25)
        else:
            # Minute mark (shorter and thinner line - White)
            clock.forward(188)
            clock.pendown()
            clock.pensize(1)
            clock.color("white")
            clock.forward(12)
        clock.penup()

    # Draw numbers (1 to 12 - Orange)
    clock.color("orange")
    for h in range(1, 13):
        clock.penup()
        clock.goto(0, 0)
        clock.setheading(90 - h * 30)
        clock.forward(148)
        # Shift down slightly to center text vertically
        clock.sety(clock.ycor() - 10)
        clock.write(str(h), align="center", font=("Arial", 14, "bold"))
        clock.penup()

    # Get current time
    now = time.localtime()
    sec = now.tm_sec
    min_ = now.tm_min
    hour = now.tm_hour % 12

    # Calculate angles
    sec_angle = sec * 6
    min_angle = min_ * 6 + sec * 0.1
    hour_angle = hour * 30 + min_ * 0.5

    # Draw hands (angle, length, color, width)
    draw_hand(hour_angle, 80, "blue", 5)
    draw_hand(min_angle, 120, "green", 3)
    draw_hand(sec_angle, 150, "red", 1)

    # Draw center pin/dot
    clock.penup()
    clock.goto(0, 0)
    clock.dot(12, "orange")
    clock.dot(6, "white")

    wn.update()

while True:
    draw_clock()
    time.sleep(1)