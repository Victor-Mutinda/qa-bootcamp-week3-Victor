# QA Bootcamp: Week 3 starter

This is your starting point for Week 3. Create your own copy with **Use this template**, then clone your copy.

## What's in here

| Folder | What it's for |
|---|---|
| `data/` | `shop.db`, a SQLite database for an online hardware shop (customers, products, orders, order_items). |
| `sql/` | Your SQL queries go here. |
| `python_basics/` | Your Python practice scripts go here. |
| `src/` | Code you will test: `chatbot/` (a returns-policy chatbot) and `agent/` (a customer-support agent). Treat both as black boxes: test them through their functions and don't read their code. |
| `tests/` | Your pytest tests. `test_setup.py` checks your environment is ready. |

## You need

Python 3.9 or newer. Check with `python3 --version` (on Windows: `python --version`).

## Set up

Create a virtual environment in the project folder:

```bash
python3 -m venv venv
```

Activate it.

Mac or Linux:

```bash
source venv/bin/activate
```

Windows:

```
venv\Scripts\activate
```

Install the packages:

```bash
pip install -r requirements.txt
```

## Run the tests

```bash
pytest
```

You should see `1 passed`. Because `pytest.ini` puts `src` on the path, your tests can import the code directly:

```python
from chatbot import ask, all_answers
from agent import run_agent
```

## Week 3 – Day 12: Data Quality and Python Validation

### 1. SQL Data Quality Checks
**Location:** `sql/data-quality.sql`

Contains five SQL queries used to investigate database data integrity. The checks cover:
- Orders referencing non-existent customers.
- Duplicate customer email addresses.
- Order items with zero or negative quantities.
- Products with negative stock.
- Orders without corresponding order items.

### 2. Python Basics
**Location:** `python_basics/`

Contains Python practice exercises completed while developing foundational Python programming skills.

### 3. Profile Validator
**Location:** `src/profile_validator.py`

A Python implementation of the Week 2 TypeScript profile validator. It uses dictionaries and the `.get()` method to safely handle missing settings and notification values.

The implementation tests three scenarios:
- A user with notifications configured.
- A user without settings.
- A user with settings but without notifications.

### How to Verify

**SQL:** Open `sql/data-quality.sql` in DBeaver, connect to the Shop database and execute the queries individually to inspect the data-quality findings.

**Python:** From the project root, activate the virtual environment if necessary and run:

```bash
python src/profile_validator.py
```

Expected output:

```text
True
False
False
```