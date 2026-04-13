from itertools import pairwise
from math import sqrt

N = 64
SCALE_SIZE = 250

def dist(a, b):
    return sqrt((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2)

def resample(points, n):
    total_dist = 0.0

    for a, b in pairwise(points):
        total_dist += dist(a, b)
    interval = total_dist / (n - 1)
    int_rem = interval

    n_points = [points[0]]

    for a, b in pairwise(points):
        seg_len = dist(a, b)
        seg_rem = seg_len

        while int_rem <= seg_rem: 
            prog = (seg_len - seg_rem + int_rem) / seg_len
            x = a[0] + prog * (b[0] - a[0])
            y = a[1] + prog * (b[1] - a[1])
            n_points.append((x, y))
            seg_rem -= int_rem
            int_rem = interval            
        
        int_rem -= seg_rem

    while len(n_points) < n:
        n_points.append(points[-1])
    
    return n_points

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

def normalize_direction(candidate, template):
    first_dist = dist(candidate[0], template[0])
    last_dist = dist(candidate[0], template[-1])

    if (last_dist < first_dist):
        candidate.reverse()
    
    return candidate


def normalize_rotational_geometry(candidate, template):
    min_avg_dist = float('inf')
    best = candidate

    for direction in [candidate, candidate[::-1]]:
        for i in range(len(direction)):
            shifted = direction[i:] + direction[:i]

            total_dist = 0.0
            for c, t in zip(shifted, template):
                total_dist += dist(c, t)

            avg_dist = total_dist / len(template)
            if avg_dist < min_avg_dist:
                min_avg_dist = avg_dist
                best = shifted
    
    return best

def score_shape(candidate, template, is_closed=False):
    if is_closed or (template[0] == template[-1]):
        candidate = normalize_rotational_geometry(candidate, template)
    else:
        candidate = normalize_direction(candidate, template)

    total_dist = 0.0
    for c, t in zip(candidate, template):
        total_dist += dist(c, t)
    
    avg_dist = total_dist / N

    score = 1 - (avg_dist / (0.5 * sqrt(2 * (SCALE_SIZE ** 2))))

    return score

def pipeline(points, use_uniform_scaling=False):
    points = resample(points, N)
    points = translate_to_origin(points)
    points = scale_to_square(points, SCALE_SIZE, use_uniform_scaling=use_uniform_scaling)
    return points