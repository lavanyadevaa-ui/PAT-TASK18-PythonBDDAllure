"""Export a test-case catalog in JSON and offline HTML, without running browsers."""
import json
from html import escape
from pathlib import Path
from behave.parser import parse_file

ROOT = Path(__file__).resolve().parents[1]
feature = parse_file(str(ROOT / "features/login.feature"))
cases = []
for scenario in feature.scenarios:
    cases.append({
        "id": next((tag for tag in scenario.tags if tag.startswith("TC")), scenario.name),
        "name": scenario.name,
        "steps": [f"{step.keyword.strip()} {step.name}" for step in scenario.steps],
        "expected": next((step.name for step in reversed(scenario.steps) if step.keyword.strip() in ("Then", "And")), "See steps"),
    })
output = ROOT / "reports"
output.mkdir(exist_ok=True)
(output / "test_cases.json").write_text(json.dumps(cases, indent=2), encoding="utf-8")
rows = "\n".join(
    "<tr><td>" + escape(case["id"]) + "</td><td>" + escape(case["name"]) +
    "</td><td>" + "<br>".join(escape(step) for step in case["steps"]) +
    "</td><td>" + escape(case["expected"]) + "</td></tr>"
    for case in cases
)
html = ("<!doctype html><html lang='en'><meta charset='utf-8'><title>Zen Portal Test Cases</title>"
        "<style>body{font-family:Arial,sans-serif;margin:2rem;color:#222}table{border-collapse:collapse;width:100%}"
        "td,th{border:1px solid #aaa;padding:10px;text-align:left;vertical-align:top}th{background:#eef}</style>"
        "<h1>Zen Portal BDD Test Cases</h1><p>Catalog only; not execution results.</p>"
        "<table><tr><th>ID</th><th>Scenario</th><th>Steps</th><th>Expected result</th></tr>" + rows + "</table></html>")
(output / "test_cases.html").write_text(html, encoding="utf-8")
print("Created reports/test_cases.json and reports/test_cases.html")
