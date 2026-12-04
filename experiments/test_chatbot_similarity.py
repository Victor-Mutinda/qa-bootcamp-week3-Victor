import pytest
from difflib import SequenceMatcher

from chatbot import all_answers

labels = {
    "q1a": True, "q1b": True, "q1c": True, "q1d": False,
    "q2a": True, "q2b": True, "q2c": False, "q2d": False,
    "q3a": True, "q3b": True, "q3c": False, "q3d": False,
    "q4a": True, "q4b": True, "q4c": False, "q4d": False,
    "q5a": True, "q5b": True, "q5c": False, "q5d": False,
}

references = {
    1: "Most items can be returned within 30 days of delivery for a full refund if unused and in the original packaging.",
    2: "Power tools such as drills, saws and sanders can be returned within 14 days of delivery if unused and in the original packaging.",
    3: "Refunds are issued to the original payment method within 5 to 7 business days after we receive the returned item.",
    4: "Return shipping is free if the item is faulty or the wrong item was sent. Otherwise, the customer pays.",
    5: "Final Sale items are non-returnable.",
}


THRESHOLD = 0.35


def similarity_check(answer, reference):
    return SequenceMatcher(
        None,
        answer.lower(),
        reference.lower()
    ).ratio()


@pytest.mark.parametrize("item", all_answers(), ids=lambda item: item["id"])
def test_similarity_against_human_labels(item):
    question_number = int(item["id"][1])
    reference = references[question_number]

    score = similarity_check(item["answer"], reference)
    result = score >= THRESHOLD
    expected = labels[item["id"]]

    assert result == expected, (
        f"{item['id']}: similarity score={score:.2f}, "
        f"threshold={THRESHOLD}, result={result}, "
        f"human label={expected}"
    )
