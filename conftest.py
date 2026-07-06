# Shared fixtures live here.
#
# Every test asks for pytest-playwright's built-in fixtures by name (page,
# context, browser). When you write your own fixture that more than one test
# needs, move it into this file and pytest will hand it to every test that
# names it. The Chunin levels are where you first do that.
#
# This file also anchors the repo root, which (together with `pythonpath = .`
# in pytest.ini) is what makes `from pages... import ...` resolve.
