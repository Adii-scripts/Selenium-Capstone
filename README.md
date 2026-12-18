# Guru99 Bank – Selenium + Pytest Automation Framework

A Page Object Model (POM) framework automating five UI test cases against the
[Guru99 Bank demo application](https://demo.guru99.com/V4/).

---

## Prerequisites

| Tool | Minimum version |
|------|----------------|
| Python | 3.9+ |
| Google Chrome **or** Microsoft Edge | Latest stable |
| pip | bundled with Python |

> **No manual driver download required.** Selenium Manager (bundled since
> Selenium 4.6) downloads the correct chromedriver or msedgedriver automatically.

---

## Setup

```bash
# 1. Clone / navigate to the project
cd guru99-bank-automation

# 2. Create a virtual environment
python -m venv venv
source venv/bin/activate          # macOS/Linux
# venv\Scripts\activate           # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure the environment
cp .env.example .env
# .env is pre-filled with sensible defaults; edit if needed.
```

---

## Generating Credentials (required for TC-3 / TC-4 / TC-5)

Guru99 credentials are single-use, valid for 20 days, and must be generated manually:

1. Visit **https://demo.guru99.com/V4/**
2. Under *"Steps To Generate Access"*, click the **"here"** hyperlink.
3. Enter your email address and click **Submit**.
4. Note the **User ID** and **Password** shown on the screen (they are also emailed).
5. Generate the Excel file (first time only):
   ```bash
   python testdata/create_testdata.py
   ```
6. Open **`testdata/TestData.xlsx`** and replace both `REPLACE_ME` values in row 2
   with the User ID and Password you received.
7. Save the file.

> Credentials expire after 20 days. Repeat steps 1-6 when they do.

---

## Running the Tests

```bash
# Run all tests (Chrome, default)
pytest -v

# Run only smoke tests
pytest -v -m smoke

# Run only login-flow tests (TC-3/4/5)
pytest -v -m login

# Run with Edge
BROWSER=edge pytest -v          # macOS/Linux
# set BROWSER=edge && pytest -v  # Windows

# Headless Chrome
HEADLESS=true pytest -v

# Run a specific test file
pytest -v tests/test_login_page.py

# Run a single test
pytest -v tests/test_login_page.py::TestLoginPage::test_tc1_login_page_title
```

---

## Switching Browsers

Edit `.env` and set:

```
BROWSER=chrome   # or: edge
```

Both browsers are supported through the same `DriverFactory`; no other code
changes are needed.

---

## Reports & Screenshots

| Artifact | Location |
|----------|----------|
| HTML report | `reports/report.html` |
| Screenshots on failure | `screenshots/<test_name>.png` |

Both directories are created automatically at runtime and are listed in
`.gitignore` (not committed to version control).

---

## Project Structure

```
guru99-bank-automation/
├── .env / .env.example          # Environment configuration
├── .gitignore
├── requirements.txt
├── pytest.ini                   # Markers, HTML report, logging
├── README.md
├── conftest.py                  # driver / settings fixtures, screenshot hook
├── config/
│   └── config.py                # Loads & validates .env
├── pages/
│   ├── base_page.py             # Explicit-wait helpers
│   ├── login_page.py            # Login page object
│   └── home_page.py             # Home page object
├── utilities/
│   ├── driver_factory.py        # Chrome / Edge creation
│   └── excel_utils.py           # ExcelUtils.read_credentials()
├── testdata/
│   ├── create_testdata.py       # One-time helper to create TestData.xlsx
│   └── TestData.xlsx            # → fill row 2 with real credentials
├── tests/
│   ├── test_login_page.py       # TC-1, TC-2  (no credentials needed)
│   └── test_login_flow.py       # TC-3, TC-4, TC-5
├── reports/                     # Generated at runtime
└── screenshots/                 # Generated at runtime
```

---

## Test Summary

| ID | Description | Credential-dependent |
|----|-------------|----------------------|
| TC-1 | Login page title | No |
| TC-2 | Login page UI elements (fields, buttons, labels) | No |
| TC-3 | Successful login (field population + home navigation) | **Yes** |
| TC-4 | Home page title after login | **Yes** |
| TC-5 | Home page elements (Manager, New Customer links) | **Yes** |

TC-3/4/5 fail with a clear message if `TestData.xlsx` is missing or still
contains the `REPLACE_ME` placeholders.
