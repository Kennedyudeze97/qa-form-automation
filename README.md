# QA Form Automation (Selenium + PyTest)

UI automation tests for a form-authentication workflow, focused on validation and message verification.

## Tech
- Python
- Selenium
- PyTest
- pytest-html (reporting)
- webdriver-manager

## Setup
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

## Run tests
pytest -q
pytest -q --html=report.html --self-contained-html
open report.html

## Test scenarios
- Invalid login shows correct error message
- Valid login succeeds and redirects to secure area
EOFcat README.md
cat README.md

open README.md

open README.md
