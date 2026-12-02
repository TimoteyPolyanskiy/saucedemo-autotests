# saucedemo-autotests

UI test automation framework for [Swag Labs](https://www.saucedemo.com/) (course project 2, "Software Quality and Testing", LNU).

Stack: Python 3.13, Selenium WebDriver, Pytest, Allure, Docker, Jenkins.

## Structure

```text
final_project/
├── pages/                  # Page Objects (every public method is an @allure.step)
│   ├── base_page.py        # BasePage: explicit waits (WebDriverWait), find, click, get_text
│   ├── login_page.py       # LoginPage: login form, error message
│   ├── inventory_page.py   # InventoryPage: cart buttons, badge, sorting, side menu / logout
│   ├── cart_page.py        # CartPage: items, remove, checkout
│   └── checkout_page.py    # CheckoutPage: shipping form, order totals, finish, final message
├── tests/                  # Test scenarios (no locators, only Page Object calls)
│   ├── flows.py            # shared flows: login, "cart -> checkout form"
│   ├── test_buying_process.py   # main E2E: login -> backpack -> cart -> checkout -> "Thank you for your order!"
│   ├── test_checkout.py    # 3 items purchase, totals arithmetic, form validation
│   ├── test_cart.py        # cart badge counter, removing items
│   ├── test_sorting.py     # 4 sort orders
│   └── test_login.py       # rejected logins, logout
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

## Test list (17 test cases, every one has 11+ Allure steps)

| Test | Cases |
|---|---|
| `test_buying_process` (main E2E) | purchase of one item up to "Thank you for your order!" |
| `test_buy_several_items` | purchase of three items |
| `test_order_total_arithmetic` | item total + tax = total on the overview page |
| `test_checkout_form_validation` | 3 cases: first name / last name / postal code missing |
| `test_cart_badge_count` | badge shows 1, 2, 3 and 2 after removing an item |
| `test_remove_items_from_cart` | removing items on the cart page until it is empty |
| `test_sorting` | 4 cases: A to Z, Z to A, price low to high, price high to low |
| `test_login_rejected` | 4 cases: locked_out_user, wrong password, empty username, empty password |
| `test_logout` | logout through the side menu |

## Install

Requirements: Python 3.10+, Google Chrome or Chromium (the driver is found in `PATH`, otherwise downloaded by webdriver-manager).

With [uv](https://docs.astral.sh/uv/) (recommended):

```bash
uv venv
uv pip install -r requirements.txt
source .venv/bin/activate        # fish: source .venv/bin/activate.fish
```

Or with plain pip:

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run tests

```bash
pytest                                   # all 17 tests, headless browser
pytest tests/test_buying_process.py      # only the main E2E purchase
HEADLESS=0 pytest                        # show the browser window
```

Without activating the environment: `uv run --no-project --with-requirements requirements.txt pytest`.

Results for Allure are written to `reports/allure-results` (configured in `pytest.ini`).

Stability check: the whole suite was run 3 times in a row headless, all runs 17/17 PASS.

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

On Linux add `-u "$(id -u):$(id -g)"` to `docker run` so that report files belong to your user (the `reports` folder must already exist and belong to you). The Allure report can then be built from `reports/allure-results` with the commands above.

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
