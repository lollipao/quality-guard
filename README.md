# QualityGuard

Automated browser tests for [SauceDemo](https://www.saucedemo.com/) using Python, pytest and Playwright.

## Setup (Windows PowerShell)

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
playwright install
```

## Run the tests

```powershell
pytest -v                                        # all tests
pytest -v --headed                               # watch the browser
pytest tests/ui/test_login.py -v                 # one file
pytest tests/ui/test_login.py::test_valid_login  # one test
```

## Project layout

- `tests/ui/` - browser tests
- `test-cases.md` - written test cases
