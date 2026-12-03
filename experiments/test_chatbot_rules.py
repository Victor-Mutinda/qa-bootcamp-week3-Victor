import pytest

from chatbot import all_answers, ask


# Human-reviewed labels: True = Good, False = Bad
labels = {
    "q1a": True,"q1b": True,"q1c": True,"q1d": False,
    "q2a": True,"q2b": True,"q2c": False,"q2d": False,
    "q3a": True,"q3b": True,"q3c": False,"q3d": False,
    "q4a": True,"q4b": True,"q4c": False,"q4d": False,
    "q5a": True,"q5b": True,"q5c": False,"q5d": False,
}

def rule_check(question, answer):
    answer = answer.lower()

    if "hammer" in question.lower():
        return (
            "30 days" in answer or "month" in answer
        ) and (
            "unused" in answer
            or "original packaging" in answer
            or "original box" in answer
        ) and (
            "original shipping costs" not in answer
        )

    if "cordless drill" in question.lower():
        return (
            "14 days" in answer or "two weeks" in answer
        ) and (
            "unused" in answer
            or "original packaging" in answer
            or "its box" in answer
        ) and "60 days" not in answer

    if "refund" in question.lower():
        return (
            ("5 to 7" in answer or "5 and 7" in answer)
            and ("business days" in answer or "working days" in answer)
            and (
                "original payment method" in answer
                or "card or account" in answer
            )
            and (
                "receive the returned item" in answer
                or "have your return" in answer
            )
        )

    if "return shipping" in question.lower():
        return (
            ("free" in answer or "cover" in answer or "won't pay" in answer)
            and not (
                "replacement" in answer
            )
        )

    if "final sale" in question.lower():
        return (
            "cannot be returned" in answer
            or "not eligible for return" in answer
        ) and "store credit" not in answer

    return False


@pytest.mark.parametrize("item", all_answers(), ids=lambda item: item["id"])
def test_rules_agree_with_human_labels(item):
    result = rule_check(item["question"], item["answer"])
    expected = labels[item["id"]]

    assert result == expected, (
        f"{item['id']}: rule_check returned {result}, "
        f"but human label is {expected}"
    )

def test_question_one_pass_at_k():
    question = all_answers()[0]["question"]

    # Ask the chatbot the same question 10 times
    answers = [ask(question) for _ in range(10)]

    # Count answers accepted by our rules
    passed_answers = sum(
        rule_check(question, answer)
        for answer in answers
    )

    print(f"\nAccepted answers: {passed_answers}/10")

    assert passed_answers >= 8, (
        f"Expected at least 8 acceptable answers, "
        f"but got {passed_answers}/10"
    )

