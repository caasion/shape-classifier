from itertools import pairwise
from math import sqrt

N = 64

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

# points = [(0, 0), (0, 25), (0, 50), (0, 75), (0, 100), (0, 125), (0, 150), (0, 175), (0, 200), (0, 225), (25, 225), (50, 225), (75, 225), (100, 225), (125, 225), (150, 225), (175, 225), (200, 225), (225, 225), (225, 200), (225, 175), (225, 150), (225, 125), (225, 100), (225, 75), (225, 50), (225, 25), (225, 0), (200, 0), (175, 0), (150, 0), (125, 0), (100, 0), (75, 0), (50, 0), (25, 0), (0, 0)]

# points = [(0, 0), (0, 25), (0, 50), (0, 75), (0, 100)]

# print(resample(points, N))

# resampled = resample(points, 100)
# for i, (a, b) in enumerate(pairwise(resampled)):
#     d = dist(a, b)
#     if abs(d - (100/99)) > 0.01:
#         print(f"gap at index {i}: {d:.4f} between {a} and {b}")