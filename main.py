from shape import candidates as candidate_samples
from shape import templates as shapes
from test import build_template_library, collect_candidates, evaluate, print_report
from single import pipeline

template_library = build_template_library()
candidates = collect_candidates()
results = evaluate(candidates, template_library)
print(pipeline(candidate_samples.triangle1))
print(pipeline(shapes.square()))
print_report(results)