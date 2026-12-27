#!/usr/bin/env bash
set -e
mkdir -p tools/reports
.venv/bin/pylint old_project/*.py old_project/tests/*.py > tools/reports/old_pylint.txt 2>&1 || true
.venv/bin/pylint new_project/app new_project/tests > tools/reports/new_pylint.txt 2>&1 || true
.venv/bin/flake8 old_project new_project/app new_project/tests > tools/reports/old_flake8.txt 2>&1 || true
.venv/bin/radon cc old_project -a -s > tools/reports/old_radon_cc.txt 2>&1 || true
.venv/bin/radon mi old_project -s > tools/reports/old_radon_mi.txt 2>&1 || true
.venv/bin/radon cc new_project/app -a -s > tools/reports/new_radon_cc.txt 2>&1 || true
.venv/bin/radon mi new_project/app -s > tools/reports/new_radon_mi.txt 2>&1 || true
.venv/bin/bandit -r old_project -f txt -o tools/reports/old_bandit.txt || true
.venv/bin/bandit -r new_project/app -f txt -o tools/reports/new_bandit.txt || true
