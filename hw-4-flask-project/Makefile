.PHONY: venv install_requirements run

venv: .venv/bin/python

.venv/bin/python:
	python3 -m venv .venv

install_requirements: venv
	.venv/bin/python -m pip install -r requirements.txt

run: venv
	.venv/bin/python server.py

test: venv
	.venv/bin/python -m pytest -v test_controllers.py