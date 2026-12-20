# 🖥️ UI Test Automation — Sauce Demo

[![UI Tests](https://github.com/JettFire/qa-ui-automation/actions/workflows/ui-tests.yml/badge.svg)](https://github.com/JettFire/qa-ui-automation/actions/workflows/ui-tests.yml)
[![Report](https://img.shields.io/badge/📊_HTML_report-live-blue)](https://jettfire.github.io/qa-ui-automation/)
![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-1.49-2EAD33?logo=playwright&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-8-0A9EDC?logo=pytest&logoColor=white)

End-to-end UI tests for **[Sauce Demo](https://www.saucedemo.com)**, a demo e-commerce web app, built with **Playwright + pytest** and the **Page Object Model**.

Tests run headless in **GitHub Actions on every push, on pull requests and every day**.
Failed tests automatically keep a **screenshot, video and Playwright trace** for debugging.
Latest report: **[open the HTML report →](https://jettfire.github.io/qa-ui-automation/)**

---

## ✅ What is covered

| Area | Checks |
|---|---|
| **Login** | valid login, locked user, wrong password, empty fields, access to protected page without login, logout |
| **Catalog** | 6 products with name / price / image, sorting A→Z, Z→A, price ↑, price ↓, product details page |
| **Cart** | add one / several products, badge counter, remove from catalog and from cart, cart kept after reload |
| **Checkout** | full end-to-end purchase, **subtotal / tax (8%) / total maths**, form validation for every required field |

**27 test cases**, including parametrised data-driven tests.

## 🐞 Known issues found by the suite

Sauce Demo has a special `problem_user` account with built-in defects. The suite catches them, and they are kept as `xfail(strict=True)`:

| ID | Bug | Steps | Expected | Actual |
|---|---|---|---|---|
| BUG-UI-01 | Wrong product images | Log in as `problem_user` → open catalog | Each product has its own image | All 6 products show the same image |
| BUG-UI-02 | Sorting broken | `problem_user` → sort by *Price (low to high)* | Products sorted by price | Order does not change |
| BUG-UI-03 | Cannot complete checkout | `problem_user` → checkout → fill *Last Name* | Text is entered, user can continue | Last Name stays empty, form shows an error |

Full bug reports are in **[qa-test-documentation](https://github.com/JettFire/qa-test-documentation)**.

## 🧱 Project structure

```
pages/                    # Page Object Model: locators + actions, no asserts
  base_page.py            # header, cart badge, burger menu, logout
  login_page.py
  inventory_page.py
  cart_page.py
  checkout_page.py
tests/
  conftest.py             # fixtures: logged-in user, page objects, test data
  test_login.py
  test_inventory.py
  test_cart.py
  test_checkout.py
.github/workflows/ui-tests.yml   # CI: headless run, job summary, artifacts, HTML report to Pages
```

## 🚀 Run locally

```bash
python -m venv .venv
source .venv/bin/activate              # Windows: .venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium

pytest                                 # headless run
pytest --headed --slowmo 300           # watch the browser
pytest -m smoke                        # critical journeys only
pytest --html=report/index.html --self-contained-html
```

## 🛠 Tech stack

Python 3.11 · Playwright · pytest · pytest-playwright · Page Object Model · pytest-html · GitHub Actions · GitHub Pages
