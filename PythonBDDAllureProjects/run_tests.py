"""Run Behave once while saving Allure results and an execution JSON report."""
import subprocess
import sys
from pathlib import Path

Path("reports/allure-results").mkdir(parents=True, exist_ok=True)
command = [sys.executable, "-m", "behave", "-f", "allure_behave.formatter:AllureFormatter",
           "-o", "reports/allure-results", "-f", "json.pretty", "-o", "reports/execution.json"]
result = subprocess.run(command, check=False)
raise SystemExit(result.returncode)
