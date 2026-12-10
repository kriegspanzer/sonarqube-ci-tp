# sonarqube-ci-tp

A small Python calculator project with pytest tests and a GitHub Actions CI
workflow.

## Run locally

Install the test dependency and run the test suite:

```bash
python -m pip install -r requirements.txt
python -m pytest
```

The calculator operations (`add`, `subtract`, `multiply`, and `divide`) are
available from `src.calculator`. Division by zero raises `ZeroDivisionError`.