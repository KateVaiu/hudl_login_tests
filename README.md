# Hudl login — Selenium + pytest-bdd

Automated BDD scenarios for validating login on hudl.com (happy path + common negative paths).

## What’s included
· Python + Selenium 4 (via Selenium Manager — no webdriver-manager needed)  
· pytest + pytest-bdd (Gherkin .feature)  
· Minimal Page Objects: LoginPage, HomePage, BasePage  
· Exact UI assertions via ui_text.py (ErrorText)  
· Tags/markers for selective runs: @smoke, @negative  

## Requirements

· Python 3.11–3.13  
· Chrome (up-to-date)  
> The browser is forced to en-US to keep UI texts stable for assertions.

## Quick start

1. Clone & enter the project
```
git clone https://github.com/KateVaiu/hudl_login_tests.git
cd hudl_login_tests  
```

2. Create & activate a virtualenv
```
python3 -m venv .venv
source .venv/bin/activate
```

3. Install dependencies
```
python3 -m pip install -U pip
python3 -m pip install -r requirements.txt
```

4. Create your .env from the template and fill it
```
cp .env.example .env
```
Edit .env and set valid credentials (do NOT commit them):
```
# .env
BASE_URL=https://www.hudl.com
VALID_EMAIL=you@example.com        # ← DO NOT commit real values
VALID_PASSWORD=yourStrongPassword  # ← DO NOT commit real values

# optional
BROWSER=chrome    
HEADLESS=true     # true|false
```
> ⚠️ For security reasons, valid login and password are intentionally excluded from the repository. .env is git-ignored. Use .env.example as a template only.

## Running tests

All tests (browser & headless are taken from .env):
```
python3 -m pytest -v
```

Choose headless explicitly:
```
python3 -m pytest -v --browser=chrome  --headless=true
python3 -m pytest -v --browser=chrome --headless=false
```

Selective runs

By tag/marker:
```
# only happy-path
python3 -m pytest -m smoke

# only negative scenarios
python3 -m pytest -m negative
```

By test name (inspect first, then run):
```
python3 -m pytest --collect-only -q tests/steps/test_login_steps.py
python3 -m pytest -v -k test_successful_login_with_valid_credentials
```

Markers are declared in pytest.ini:
```
[pytest]
addopts = -q -ra -v
markers =
    smoke: fast critical checks
    negative: negative-path scenarios (invalid input / errors)
```

## Scenarios (Gherkin)

tests/features/login.feature covers:

· @smoke Successful login with valid credentials  
· @negative Invalid email shows error (Scenario Outline with examples)  
· @negative Empty password shows error  
· @negative Wrong email/password pair is rejected  

## Security

· Never commit real credentials or tokens.  
· .env is git-ignored and stays local.  
· Share only .env.example in PRs.  

## Dependencies

See requirements.txt (soft pins to avoid unexpected major upgrades). Install with:
```
python3 -m pip install -U -r requirements.txt
```
