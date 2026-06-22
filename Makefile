PYTHON ?= python3

.PHONY: install lint test run-fake-eval run-dashboard

install:
	$(PYTHON) -m pip install --upgrade pip
	$(PYTHON) -m pip install -e ".[dev]"

lint:
	$(PYTHON) -m ruff check .

test:
	$(PYTHON) -m pytest

run-fake-eval:
	$(PYTHON) scripts/run_fake_eval.py

run-dashboard:
	$(PYTHON) -m streamlit run app/dashboard.py
