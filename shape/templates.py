def horizontal_line():
    points = []
    for i in range(10):
        x = i * 25
        y = 0
        points.append((x, y))
    return points

def vertical_line():
    points = []
    for i in range(10):
        x = 0
        y = i * 25
        points.append((x, y))
    return points

def v_shape():
    points = []
    for i in range(5):
        x = i * 25
        y = i * 25
        points.append((x, y))
    points.append((125, 125))
    for i in range(5):
        x = (i + 5) * 25
        y = (4 - i) * 25 
        points.append((x, y))
    return points

def caret_shape():
    points = []
    for i in range(5):
        x = i * 25
        y = -i * 25
        points.append((x, y))
    points.append((125, -125))
    for i in range(5):
        x = (i + 5) * 25
        y = -(4 - i) * 25 
        points.append((x, y))
    return points

def triangle():
    points = []
    for i in range(5):
        x = i * 25
        y = (5 - i) * 25
        points.append((x, y))
    points.append((125, 0))
    for i in range(5):
        x = (i + 5) * 25
        y = (i + 1) * 25
        points.append((x, y))
    for i in range(9):
        x = (8 - i) * 25
        y = 125
        points.append((x, y))
    return points

def square():
    points = []
    for i in range(9):
        x = 0
        y = i * 25
        points.append((x, y))
    for i in range(9):
        x = i * 25
        y = 225
        points.append((x, y))
    for i in range(9):
        x = 225
        y = (9 - i) * 25
        points.append((x, y))
    for i in range(10):
        x = (9 - i) * 25
        y = 0
        points.append((x, y))
    return points

# shape = square()
# print(shape)

# shapes = {
#     "horizontal_line": horizontal_line(),
#     "vertical_line": vertical_line(),
#     "v_shape": v_shape(),
#     "caret_shape": caret_shape(),
#     "triangle": triangle(),
#     "square": square()
# }

# for name, points in shapes.items():
#     print(f"{name}: first={points[0]} last={points[-1]} count={len(points)}")