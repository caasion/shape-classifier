from math import sqrt

from components.resampling import dist, N
from components.scaling_and_translation import SCALE_SIZE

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