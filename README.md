# QA Bootcamp: Week 3 starter

This is your starting point for Week 3. Create your own copy with **Use this template**, then clone your copy.

## What's in here

| Folder | What it's for |
|---|---|
| `data/` | `shop.db`, a SQLite database for an online hardware shop (customers, products, orders, order_items). |
| `sql/` | Your SQL queries go here. |
| `python_basics/` | Your Python practice scripts go here. |
| `src/` | Code you will test: `chatbot/` (a returns-policy chatbot) and `agent/` (a customer-support agent). Treat both as black boxes: test them through their functions and don't read their code. |
| `tests/` | Your pytest regression tests, including API, database data-quality, environment and agent tests. |
| `experiments/` | Exploratory chatbot evaluation experiments, separate from the main regression test suite. |

## You need

Python 3.9 or newer. Check with `python3 --version` (on Windows: `python --version`).

## Set up

Create a virtual environment in the project folder:

```bash
python3 -m venv venv
```

Activate it.

**Mac or Linux:**

```bash
source venv/bin/activate
```

**Windows PowerShell:**

```bash
.\venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```bat
venv\Scripts\activate.bat
```

Install the packages:

```bash
pip install -r requirements.txt
```

## Run the tests

Run the regression tests in `tests/`:

```bash
pytest tests/ -v
```

Display the reason for each expected failure:

```bash
pytest tests/ -rx
```

Run the chatbot evaluation experiments in `experiments/`:

```bash
pytest experiments/
```

Run a specific test file:

```bash
pytest tests/test_cart.py -v
pytest tests/test_shop_data.py -v
pytest tests/test_agent.py -v
pytest experiments/test_chatbot_rules.py -v
```

Because `pytest.ini` puts the project root and `src` on the path, your tests can import the code directly:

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

## Week 3 – Day 13: API Testing and Automated Data Quality Tests

### 1. API Cart Tests

**Location:** `tests/test_cart.py`

Contains automated API tests for the Practice Software Testing application.

The tests cover:

- Adding an existing product to a cart.
- Retrieving cart contents and verifying that the product was added.
- Rejecting a request when the required `quantity` field is missing.
- Verifying that the API returns HTTP 422 and an error message mentioning `quantity`.

### 2. Database Fixture and Cleanup

**Location:** `tests/conftest.py`

Contains reusable pytest fixtures:

- `cart`: Creates a cart before a test and deletes it afterwards, including when a test fails.
- `db`: Opens `data/shop.db` in read-only mode, provides the database connection to tests and closes it afterwards.

### 3. Automated Database Data Quality Tests

**Location:** `tests/test_shop_data.py`

Converts the first two SQL data-quality checks from `sql/data-quality.sql` into automated pytest tests.

The tests verify:

- `test_every_order_has_a_customer`: Checks that every order references an existing customer.
- `test_no_customers_share_email_addresses`: Checks that no two customers share an email address.

Each test executes its SQL query and asserts that no violating rows are returned.

**Known Data Quality Findings:**

The database currently contains:

- Three orders referencing customer IDs that do not exist.
- Two duplicate customer email groups, with each email appearing twice.

Both checks are marked `pytest.mark.xfail(strict=True)` because the database currently contains the known defects listed above. Their SQL queries and assertions remain active, and `pytest -rx` shows why each is expected to fail.

### How to Verify

Run the API cart tests:

```bash
pytest tests/test_cart.py -v
```

Run the database data-quality tests:

```bash
pytest tests/test_shop_data.py -v
```

Run the complete test suite:

```bash
pytest -v
```

**Note:** The database checks report as expected failures because of the known violations described above. The API tests require the configured external service to be available.

## Week 3 – Day 13: Chatbot Evaluation and AI Agent Testing

### 1. Rules-Based Chatbot Evaluation

**Location:** `experiments/test_chatbot_rules.py`

Contains rules-based checks for evaluating chatbot answers against the returns policy.

The experiment:

- Uses human-labelled answers as the expected results.
- Checks policy requirements using keywords, conditions and timeframes.
- Compares automated rule results against human judgements.
- Includes a pass-at-k experiment to assess whether the chatbot consistently produces acceptable answers across repeated attempts.

### 2. Similarity-Based Chatbot Evaluation

**Location:** `experiments/test_chatbot_similarity.py`

Uses Python's `difflib.SequenceMatcher` to compare chatbot answers against reference policy answers.

The experiment evaluates whether text similarity can identify correct answers and distinguish incorrect answers. It also demonstrates that similar wording does not necessarily mean an answer is factually correct.

### 3. LLM Judge Evaluation

The chatbot evaluation exercise also explored using an LLM judge to assess answers against a defined rubric.

The rubric categorises answers as:

- **Correct:** Accurately communicates the policy.
- **Correct but incomplete:** Contains no incorrect information but omits relevant details.
- **Incorrect:** Contradicts the policy or introduces unsupported claims.
- **Unclear:** Does not provide enough information to determine correctness.

The same eight answers were evaluated in two separate chats to compare classification accuracy and consistency against human labels.

### 4. Mock Support Agent Tests

**Location:** `tests/test_agent.py`

Contains parametrized regression tests for the mock customer-support agent, imported using `from agent import run_agent`.

The tests cover four areas:

- Correct tool selection and prevention of forbidden tool calls.
- Correct tool arguments, including order IDs and refund amounts.
- Correct final order statuses.
- Execution using no more than the necessary number of steps.

The tests use expected behaviour derived from the business rules rather than the agent's actual responses.

**Known Agent Defects:**

The following cases are marked `pytest.mark.xfail(strict=True)` only for the test assertions that expose the observed behavior:

- Request 3 passes the refund amount as the string `"80"`; the refund tool implementation accepts only numeric `int` or `float` values. Only the argument-validation case is expected to fail.
- Request 4 attempts to refund delivered order 2002 instead of cancelling it, changes its status to refunded, and performs an unnecessary step. The tool-selection, argument-validation, order-status and step-count cases are expected to fail.
- Request 5 cancels order 1003 when the customer asked only for its status, changing its status and performing an unnecessary step. The tool-selection, argument-validation, order-status and step-count cases are expected to fail.

The agent implementation and expected test values should not be changed simply to make the tests pass. `strict=True` makes an unexpected pass a test failure, so the marker must be reviewed when a known defect is fixed.

### How to Verify

Run the chatbot experiments:

```bash
pytest experiments/ -v
```

Run the agent regression tests:

```bash
pytest tests/test_agent.py -v
```

Run all regression tests:

```bash
pytest -v
```

**Note:** Some tests are expected to fail because they expose known defects in the database and mock support agent. The chatbot experiments may also report failures where automated evaluation methods disagree with human-labelled answers or where the chatbot does not meet the pass-at-k threshold.

## Test Suite Reference and Known Blockers

The files under `tests/` cover the following:

| File | Coverage |
|---|---|
| `tests/test_agent.py` | Parameterized mock-agent checks for tool selection, arguments, resulting order statuses and number of tool calls. |
| `tests/test_api.py` | Basic product-list API response, product count, name and price checks. |
| `tests/test_capstone_NewShopRules.py` | Local database checks for positive product prices and valid order statuses. |
| `tests/test_capstone_StockReducesAfterOrder.py` | External API flow intended to verify stock reduction after a successful invoice/order flow. |
| `tests/test_capstone_admin_Update_Stock.py` | External admin API flow intended to read, update and restore a product's stock. |
| `tests/test_cart.py` | External cart API checks for adding a product and rejecting a missing quantity. |
| `tests/test_profile_validator.py` | Notification behavior for user profiles, including parameterized input cases. |
| `tests/test_pytest_basics.py` | Weather classification, division and parameterized prime-number checks. |
| `tests/test_setup.py` | Python version, database file and required SQLite tables. |
| `tests/test_shop_data.py` | Local database integrity checks for customer references and duplicate emails. |
| `tests/conftest.py` | Shared fixtures for creating/deleting a remote cart and opening the local database read-only. |

### Expected Failures

The strict expected failures are limited to:

- `test_shop_data.py`: three orders reference missing customer IDs; two groups of customers have duplicate email addresses.
- `test_agent.py`, request 3 argument validation: refund amount is supplied as a string even though the refund implementation requires a number.
- `test_agent.py`, requests 4 and 5: incorrect refund/cancel actions, resulting order-status changes, and unnecessary calls described above.

`strict=True` means a case that starts passing unexpectedly is reported as a failure. This highlights that the known defect may have been fixed and that its marker needs review.

### External Stock API Investigation

- The admin stock test uses `https://api-with-bugs.practicesoftwaretesting.com` for login, product retrieval, update and restore. It posts the email/password JSON to `/users/login`, reads `access_token`, and passes it as a Bearer token to subsequent requests on that same base URL. The code is internally consistent, but the reason for intermittent HTTP 401 responses cannot be established from the repository alone. The test is not marked xfail. Also, although it is parameterized with 10, 20 and 0, it overwrites the parameter with 20 inside the test, so every case currently tries the same stock value; this was left unchanged while the authentication issue remains unresolved.
- The stock-reduction test uses `https://api.practicesoftwaretesting.com` for login, product retrieval/update, cart-item addition, payment and invoice creation. Its `cart` fixture also creates and deletes the cart on that same normal API base URL, so this code does not mix cart IDs across the normal and `api-with-bugs` environments. A public, unauthenticated product lookup returned HTTP 404 for the configured product ID on the normal API; the same ID returned HTTP 200 on the buggy API, with product ID `1` and name `Combination Pliers`. This does not establish shared products, users, carts or orders between environments. The test is marked `pytest.mark.skip` until a single environment supports numeric stock and reliable cart creation; its stock assertion remains unchanged.

The admin stock test and cart/API tests call external services; run them only when the intended test environment and credentials are available. The skipped stock-reduction test does not make remote requests. The remote API state and credentials could not be validated from repository code alone.