# Selenium Docker Demo

This is a minimal Selenium demo for checking that Selenium can drive Chrome in a Docker environment.

## What it contains

- `web/`: a tiny static page that the browser will open.
- `tests/test_robot_check.py`: a pytest test that connects to Selenium Remote WebDriver, opens the page, types a name, clicks a button, and checks the result text.
- `docker-compose.yml`: three services:
  - `selenium`: Selenium standalone Chromium. This works natively on Apple Silicon Macs.
  - `demo-web`: a Python HTTP server for the demo page.
  - `tests`: the Python test runner.

## Run in Docker

```bash
docker compose up --build --abort-on-container-exit --exit-code-from tests
```

When the test finishes, stop and remove the containers:

```bash
docker compose down
```

## Watch the browser

The Selenium container exposes noVNC on port `7900`.

Open:

```text
http://localhost:7900
```

The default Selenium noVNC password is:

```text
secret
```

## Run locally against Docker Selenium

Start Selenium and the demo page:

```bash
docker compose up --build selenium demo-web
```

In another terminal:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
SELENIUM_REMOTE_URL=http://localhost:4444 TEST_APP_URL=http://localhost:8000 pytest -q
```
