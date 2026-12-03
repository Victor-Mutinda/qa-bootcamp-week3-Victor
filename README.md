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

**Windows:**

```bash
venv\Scripts\activate
```

Install the packages:

```bash
pip install -r requirements.txt
```

## Run the tests

Run the regression tests in `tests/`:

```bash
pytest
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

Because `pytest.ini` puts `src` on the path, your tests can import the code directly:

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

These two data-quality tests are expected to fail until the underlying database issues are addressed. Their failures demonstrate that the automated checks successfully detect existing data problems.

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

**Note:** The database data-quality tests are expected to report failures because of the known violations described above. The API tests should pass when the application is available and behaving as expected.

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

The tests identified the following issues:

- The refund amount for order 2001 was passed as a string instead of a numeric value.
- The agent attempted to refund delivered order 2002 when asked to cancel it.
- The agent changed order 2002's status from delivered to refunded.
- The agent cancelled order 1003 when the customer only requested its status.

These failures are intentional findings from testing the existing agent. The agent implementation and expected test values should not be changed simply to make the tests pass.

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