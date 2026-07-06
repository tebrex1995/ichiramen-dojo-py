# IchiRamen Dojo (Python + Playwright)

The practice repo for the [Shinobi Dojo](https://aleksatvrdisic.dev/dojo/), a
hands-on course that teaches UI test automation with Playwright and pytest by
having you make real failing tests pass against a live web app.

You do not read your way through this. Each level in the Dojo gives you one
small idea, then sends you here to open a file, fix the one missing piece, and
run it until your terminal shows `1 passed`. Then you go back, tick the level,
and unlock the next one.

The app under test (IchiRamen, a ramen-ordering single page app) is served
live, so you only need this repo and a browser. Nothing to stand up locally.

## Prerequisites

- Python 3.11 or newer
- git

## One-time setup

```bash
git clone https://github.com/tebrex1995/ichiramen-dojo-py
cd ichiramen-dojo-py
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
```

Pinned toolchain: `playwright 1.60.0`, `pytest 8.4.2`, `pytest-playwright 0.7.0`.

## Running tests

Run one file:

```bash
pytest tests/academy/test_a1_setup.py
```

Run a whole rank:

```bash
pytest tests/academy
```

Run everything:

```bash
pytest
```

Tests hit the live app via `base_url` in `pytest.ini`, so `page.goto(...)` takes
a relative path like `/dojo/app/index.html`. To run fully offline instead, serve
the app repo's `src/` on a local port and add `--base-url http://localhost:8099`.

## How the files are laid out

```
pages/          page objects you build up across the Genin and Chunin ranks
tests/
  academy/      A1-A8   setup, locators, first assertions
  genin/        G1-G6   data-driven tests and the Page Object Model
  chunin/       C1-C4   fixtures, storage_state auth reuse, components
  jonin/        SJ1-SJ2 + flash deal   API requests and network mocking
  anbu/         shadow DOM, iframes, drag-and-drop
conftest.py     shared fixtures
pytest.ini      base_url + pythonpath
```

Most files ship red on purpose: a starter with one missing line, a wrong value,
or a `# TODO`. That missing piece is the exercise. A few files are marked
"do not edit" in the Dojo because they are given to you complete, and one
(`tests/chunin/test_c2_capture_state.py`) ships green and is meant to be run once
to produce `auth/state.json`.

## CI

This repo is a GitHub template. Click "Use this template" to make your own copy,
and the workflow at `.github/workflows/tests.yml` runs your suite on every push
and pull request with no extra setup.

Heads up: this template's own CI badge is red, and that is expected. The files
here ship as unsolved starters, so a plain `pytest` run fails until you fill in
the missing pieces. Your copy goes green as you work through the ranks and
complete the exercises.

## The Dojo

Start at [aleksatvrdisic.dev/dojo](https://aleksatvrdisic.dev/dojo/) and work the
ranks in order. Come here when a level tells you to.
