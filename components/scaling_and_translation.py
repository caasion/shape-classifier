SCALE_SIZE = 250

def bounding_box(points):
    min_x = points[0][0]
    min_y = points[0][1]
    max_x = points[0][0]
    max_y = points[0][1]
    for p in points:
        if p[0] < min_x: min_x = p[0]
        if p[0] > max_x: max_x = p[0]
        if p[1] < min_y: min_y = p[1]
        if p[1] > max_y: max_y = p[1]

    width = max_x - min_x
    height = max_y - min_y
    return (width, height)

def scale_to_square(points, size, use_uniform_scaling=False):
    width, height = bounding_box(points)
    min_x = min(p[0] for p in points)
    min_y = min(p[1] for p in points)
    n_points = []

    if use_uniform_scaling:
        max_dim = max(width, height)
        scale = (size / max_dim) if max_dim != 0 else 0.0
        scale_x = scale
        scale_y = scale
    else:
        scale_x = (size / width) if width != 0 else 0.0
        scale_y = (size / height) if height != 0 else 0.0

    for p in points:
        new_x = (p[0] - min_x) * scale_x
        new_y = (p[1] - min_y) * scale_y
        n_points.append((new_x, new_y))
    return n_points

def centroid(points):
    sum_x = 0.0
    sum_y = 0.0
    for p in points:
        sum_x += p[0]
        sum_y += p[1]
    avg_x = sum_x / len(points)
    avg_y = sum_y / len(points)
    return (avg_x, avg_y)

def translate_to_origin(points):
    c = centroid(points)
    n_points = []
    for p in points:
        new_x = p[0] - c[0]
        new_y = p[1] - c[1]
        n_points.append((new_x, new_y))
    return n_points

# points = [(0, 0), (0, 25), (0, 50), (0, 75), (0, 100), (0, 125), (0, 150), (0, 175), (0, 200), (0, 225), (25, 225), (50, 225), (75, 225), (100, 225), (125, 225), (150, 225), (175, 225), (200, 225), (225, 225), (225, 200), (225, 175), (225, 150), (225, 125), (225, 100), (225, 75), (225, 50), (225, 25), (225, 0), (200, 0), (175, 0), (150, 0), (125, 0), (100, 0), (75, 0), (50, 0), (25, 0), (0, 0)]

# scale_to_square(points, SCALE_SIZE)