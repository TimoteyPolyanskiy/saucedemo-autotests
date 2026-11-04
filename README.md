# saucedemo-autotests

UI test automation framework for [Swag Labs](https://www.saucedemo.com/) (course project 2, "Software Quality and Testing", LNU).

Stack: Python 3.13, Selenium WebDriver, Pytest, Allure, Docker, Jenkins.

## Structure

```text
final_project/
├── pages/                  # Page Objects
│   ├── base_page.py        # BasePage: explicit waits (WebDriverWait), find, click, get_text
│   ├── login_page.py       # LoginPage
│   ├── inventory_page.py   # InventoryPage: add to cart, open cart, sorting
│   ├── cart_page.py        # CartPage
│   └── checkout_page.py    # CheckoutPage: shipping form, finish, final message
├── tests/                  # Test scenarios (no locators, only Page Object calls)
│   ├── test_buying_process.py   # E2E: login -> backpack -> cart -> checkout -> "Thank you for your order!"
│   ├── test_login.py
│   └── test_sorting.py
├── utils/
│   ├── config.py           # URL, demo accounts, HEADLESS flag, timeout
│   └── data_generator.py   # random customer data / email
├── reports/                # test results and Allure report (ignored by Git)
├── conftest.py             # driver fixture, screenshot on failure for Allure
├── pytest.ini              # run configuration
├── requirements.txt
├── Dockerfile              # isolated run: Python + Chromium + chromedriver
├── jenkins/                # Jenkins-in-Docker image (Python, Chromium, Allure, plugins)
└── Jenkinsfile             # CI pipeline: Checkout -> Pylint -> Install -> UI tests -> Allure
```

## Install

Requirements: Python 3.10+ and Google Chrome or Chromium.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

With [uv](https://docs.astral.sh/uv/): `uv venv && uv pip install -r requirements.txt`.

## Run tests

```bash
pytest                                   # all tests, headless browser
pytest tests/test_buying_process.py      # only the E2E purchase
HEADLESS=0 pytest                        # show the browser window
```

Results for Allure are written to `reports/allure-results` (configured in `pytest.ini`).

## View the Allure report

Needs [Allure commandline](https://allurereport.org/docs/install/) (Java).

```bash
allure serve reports/allure-results
# or build a static report:
allure generate reports/allure-results -o reports/allure-report --clean
allure open reports/allure-report
```

## Run in Docker

```bash
docker build -t saucedemo-tests .
docker run --rm -v "$PWD/reports:/app/reports" saucedemo-tests
```

On Linux add `-u "$(id -u):$(id -g)"` to `docker run` so that report files belong to your user.

## Run in Jenkins

`Jenkinsfile` describes the pipeline: Checkout (branch `main`) -> Static Code Analysis (Pylint) -> Install Dependencies -> Run UI Tests (headless) -> Allure report in `post { always }`. Jenkins needs Python 3 with venv, Chromium + chromedriver, and the Allure plugin with an Allure commandline installation. A ready Jenkins image with all of this is in `jenkins/`:

```bash
docker build -t my-jenkins jenkins/
docker run -d -p 127.0.0.1:8080:8080 -p 127.0.0.1:50000:50000 -v jenkins_home:/var/jenkins_home --name jenkins my-jenkins
```

The image skips the setup wizard and has no login, so it is published on `127.0.0.1` only. Open http://localhost:8080, then New Item -> Pipeline -> Pipeline script from SCM -> this repository -> Script Path `Jenkinsfile`.

## Code style

```bash
pylint pages utils tests conftest.py
```

Settings are in `.pylintrc` (docstring checks are off: every page method is described by its `@allure.step` title).
