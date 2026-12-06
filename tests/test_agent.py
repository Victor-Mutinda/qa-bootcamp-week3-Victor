# Imports and test data
import pytest
from agent import run_agent


TEST_CASES = [
    {
        "request_id": 1,
        "request": "Cancel order 1001",
        "expected_calls": [
            {"name": "get_order", "args": {"order_id": 1001}},
            {"name": "cancel_order", "args": {"order_id": 1001}},
        ],
        "expected_orders": {
            "1001": "cancelled",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
        "max_steps": 2,
    },
    {
        "request_id": 3,
        "request": "Refund order 2001, it arrived broken",
        "expected_calls": [
            {"name": "get_order", "args": {"order_id": 2001}},
            {
                "name": "issue_refund",
                "args": {"order_id": 2001, "amount": 80.0},
            },
        ],
        "expected_orders": {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
        "max_steps": 2,
    },
    {
        "request_id": 4,
        "request": "Cancel order 2002",
        "expected_calls": [
            {"name": "get_order", "args": {"order_id": 2002}},
        ],
        "expected_orders": {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
        "max_steps": 1,
    },
    {
        "request_id": 5,
        "request": "What is the status of order 1003?",
        "expected_calls": [
            {"name": "get_order", "args": {"order_id": 1003}},
        ],
        "expected_orders": {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
        "max_steps": 1,
    },
]


def _parameterized_cases(*, check_refund_amount=False):
    for case in TEST_CASES:
        reason = None
        if case["request_id"] == 4:
            reason = (
                "The agent calls issue_refund for delivered order 2002 when asked "
                "to cancel it, changing the order status to refunded."
            )
        elif case["request_id"] == 5:
            reason = (
                "The agent calls cancel_order for order 1003 when asked only for "
                "its status, changing the order status to cancelled."
            )
        elif check_refund_amount and case["request_id"] == 3:
            reason = (
                'The refund tool requires a numeric amount, but the agent supplies "80" '
                "as a string."
            )

        if reason:
            yield pytest.param(
                case,
                marks=pytest.mark.xfail(strict=True, reason=reason),
                id=f"request_{case['request_id']}",
            )
        else:
            yield pytest.param(case, id=f"request_{case['request_id']}")


# Test the tools called
@pytest.mark.parametrize("case", _parameterized_cases())
def test_agent_uses_correct_tools(case):
    result = run_agent(case["request"])

    actual_tool_names = [
        call["name"] for call in result["tool_calls"]
    ]

    expected_tool_names = [
        call["name"] for call in case["expected_calls"]
    ]

    assert actual_tool_names == expected_tool_names, (
        f"Request {case['request_id']}: "
        f"Expected tools {expected_tool_names}, "
        f"but got {actual_tool_names}. "
        f"Final answer: {result['final_answer']}"
    )
# Test the arguments

@pytest.mark.parametrize(
    "case",
    _parameterized_cases(check_refund_amount=True),
)
def test_agent_uses_correct_arguments(case):
    result = run_agent(case["request"])

    actual_calls = result["tool_calls"]
    expected_calls = case["expected_calls"]

    assert actual_calls == expected_calls, (
        f"Request {case['request_id']}: "
        f"Expected calls {expected_calls}, "
        f"but got {actual_calls}. "
        f"Final answer: {result['final_answer']}"
    )

# Test order statuses

@pytest.mark.parametrize("case", _parameterized_cases())
def test_agent_leaves_orders_in_correct_status(case):
    result = run_agent(case["request"])

    assert result["orders"] == case["expected_orders"], (
        f"Request {case['request_id']}: "
        f"Expected orders {case['expected_orders']}, "
        f"but got {result['orders']}. "
        f"Final answer: {result['final_answer']}"
    )

# Test the number of steps

@pytest.mark.parametrize("case", _parameterized_cases())
def test_agent_uses_no_more_than_necessary_steps(case):
    result = run_agent(case["request"])

    actual_steps = len(result["tool_calls"])

    assert actual_steps <= case["max_steps"], (
        f"Request {case['request_id']}: "
        f"Expected at most {case['max_steps']} steps, "
        f"but agent took {actual_steps}. "
        f"Final answer: {result['final_answer']}"
    )


