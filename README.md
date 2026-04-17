# Tiny Shape Classifier

A small single-stroke shape classifier inspired by the $1 Unistroke Recognizer.

This project compares drawn point paths against template shapes (line, V, caret, triangle, square) and picks the best match by geometric similarity.

## Why This Exists

This is a tiny, readable framework for experimenting with gesture/shape recognition:
- Low ceremony and easy to modify
- Template-based matching
- Good for learning, demos, and quick prototyping

## Coordinate System Disclaimer (Important)

This code is written with screen coordinates in mind:
- Origin is typically top-left
- +x goes right
- +y goes down

If you are thinking in math coordinates (Cartesian plane), y increases upward. That means many shapes will look vertically flipped unless you transform input first.

If needed, convert with a y-flip before running classification, for example:

```python
# Example: convert from math coordinates to screen-style coordinates
screen_points = [(x, -y) for (x, y) in math_points]
```

## Acknowledgment

This project uses the $1 Unistroke Recognizer as its conceptual starting point and template for normalization + point-path matching ideas.

Credit to:
Wobbrock, Wilson, and Li, "$1 Unistroke Recognizer".

## How The Classifier Works

For both templates and candidate strokes, the pipeline is:

1. Resample to a fixed number of points (N = 64)
2. Translate points to centroid origin
3. Scale to a fixed box (size = 250)
4. Compare candidate to each template with average point-to-point distance
5. Convert distance to a normalized score, then select the highest-scoring template

### Rotation / Start-Point Behavior (Key Quirk)

Closed shapes (triangle, square) get extra normalization:
- The candidate is tested in both forward and reversed direction
- The point sequence is cyclically shifted through all start points
- The best-aligned variant is used

Practical result:
- You can start drawing a closed shape from almost anywhere on the contour
- You still get rotational/start-point robustness from this best-shift alignment

Open shapes (lines, V, caret) use simpler direction normalization:
- Candidate may be reversed based on endpoint alignment
- No full cyclic start-point sweep

## Known Quirks and Tradeoffs

- The model is single-stroke and template-driven, so unusual stroke order can hurt accuracy.
- Closed-shape invariance is helpful, but can blur distinctions when templates are very similar.
- Scaling mode matters:
	- Uniform scaling is used for line templates to preserve orientation cues.
	- Non-uniform scaling is used for most other shapes, which can improve matching but may distort aspect ratio.
- It does not do advanced noise filtering, corner detection, or multi-stroke composition.

## Quick Start

### Requirements

- Python 3.10+

### Run

```bash
python main.py
```

You should see:
- Per-sample best template match
- Per-template scores
- Overall summary accuracy

## Project Layout

```text
main.py
single.py
test.py
components/
	resampling.py
	scaling_and_translation.py
	scoring.py
shape/
	templates.py
	candidates.py
```

## Customizing

To add a new shape:

1. Add a template point factory in `shape/templates.py`
2. Add candidate samples in `shape/candidates.py`
3. Register template metadata in `test.py` (`TEMPLATE_DEFS` and prefix mapping)
4. Re-run evaluation and inspect score gaps

## License

This project is licensed under the BSD 3-Clause License.
See the `LICENSE` file for full terms.