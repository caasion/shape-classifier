import re

from single import pipeline, score_shape
from shape import candidates as candidate_samples
from shape import templates as shapes


TEMPLATE_DEFS = {
    "horizontal_line": {
        "factory": shapes.horizontal_line,
        "is_closed": False,
        "use_uniform_scaling": True,
    },
    "vertical_line": {
        "factory": shapes.vertical_line,
        "is_closed": False,
        "use_uniform_scaling": True,
    },
    "v_shape": {
        "factory": shapes.v_shape,
        "is_closed": False,
        "use_uniform_scaling": False,
    },
    "caret_shape": {
        "factory": shapes.caret_shape,
        "is_closed": False,
        "use_uniform_scaling": False,
    },
    "triangle": {
        "factory": shapes.triangle,
        "is_closed": True,
        "use_uniform_scaling": False,
    },
    "square": {
        "factory": shapes.square,
        "is_closed": True,
        "use_uniform_scaling": False,
    },
}

PREFIX_TO_TEMPLATE = {
    "hline": "horizontal_line",
    "vline": "vertical_line",
    "vshape": "v_shape",
    "caret": "caret_shape",
    "triangle": "triangle",
    "square": "square",
}


def build_template_library():
    library = {}
    for name, meta in TEMPLATE_DEFS.items():
        library[name] = {
            "points": pipeline(
                meta["factory"](),
                use_uniform_scaling=meta["use_uniform_scaling"],
            ),
            "is_closed": meta["is_closed"],
            "use_uniform_scaling": meta["use_uniform_scaling"],
        }
    return library


def collect_candidates():
    found = []
    pattern = re.compile(r"^([a-z_]+?)(\d+)$")

    for name, points in vars(candidate_samples).items():
        match = pattern.match(name)
        if not match:
            continue
        if not isinstance(points, list):
            continue

        prefix, idx = match.groups()
        expected_template = PREFIX_TO_TEMPLATE.get(prefix)
        if expected_template is None:
            continue

        use_uniform_scaling = TEMPLATE_DEFS[expected_template]["use_uniform_scaling"]

        found.append(
            (
                prefix,
                int(idx),
                name,
                expected_template,
                pipeline(points, use_uniform_scaling=use_uniform_scaling),
            )
        )

    found.sort(key=lambda row: (row[0], row[1]))
    return found


def evaluate(candidates, template_library):
    results = []

    for _, _, sample_name, expected_template, candidate_points in candidates:
        scores = {}
        for template_name, template_data in template_library.items():
            score = score_shape(
                candidate_points,
                template_data["points"],
                is_closed=template_data["is_closed"],
            )
            scores[template_name] = score

        best_template = max(scores, key=scores.get)
        results.append(
            {
                "sample": sample_name,
                "expected": expected_template,
                "best": best_template,
                "scores": scores,
            }
        )

    return results


def print_report(results):
    total = len(results)
    correct = 0

    print("\nAll candidates vs all templates\n")
    for result in results:
        sample_name = result["sample"]
        expected = result["expected"]
        best = result["best"]
        is_correct = best == expected
        if is_correct:
            correct += 1

        status = "OK" if is_correct else "MISMATCH"
        print(f"{sample_name:10} expected={expected:15} best={best:15} {status}")

        ranked = sorted(result["scores"].items(), key=lambda item: item[1], reverse=True)
        for template_name, score in ranked:
            print(f"    {template_name:15} {score:.4f}")
        print()

    accuracy = (correct / total) if total else 0.0
    print(f"Summary: {correct}/{total} correct ({accuracy:.1%})")