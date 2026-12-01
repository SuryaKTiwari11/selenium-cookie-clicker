# Cookie Clicker Selenium Automation

A small Python and Selenium project that automates the Cookie Clicker browser game. It clears the site's browser data, clicks the main cookie, and buys an affordable building.

## What it demonstrates

- Starting and closing a Chrome WebDriver session.
- Locating page elements by ID and XPath.
- Waiting for elements before interacting with them.
- Clearing site cookies, `localStorage`, and `sessionStorage`.
- Reading values from the page and making decisions from them.

## Requirements

- Python 3.10 or newer
- Google Chrome
- Internet access to open Cookie Clicker

Selenium Manager handles the matching ChromeDriver automatically; you do not need to download `chromedriver.exe` manually.

## Run on Windows

Open PowerShell in this project folder:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

The script runs for 30 seconds and then closes Chrome.

## How it works

1. Opens Cookie Clicker in Chrome.
2. Deletes the site's browser cookies and clears its local and session storage.
3. Reloads the page and selects English if the language prompt appears.
4. Waits for the main cookie and counter, then clicks and checks the balance.
5. Buys one of the first four buildings when there are enough cookies.
6. Closes the browser when the run finishes.

## Known limitation

This project depends on the external game's page and element IDs. During one run, the site returned HTTP 403 for required game resources, so the game remained on its loading page and Selenium timed out waiting for the game to initialize. If that happens, try again later or from a network where the game loads. It is an external-site restriction, not a local ChromeDriver setup error.

## Project files

- `main.py` — Selenium automation.
- `requirements.txt` — Python dependency.
- `README.md` — setup and project notes.

This is a learning project, not a production test framework.
