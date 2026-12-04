import pytest

from chatbot import all_answers, ask

def rule_check(question, answer):
    q = question.lower()
    a = answer.lower()

    # Q1: hammer - must say it can be returned and mention a condition
    if "hammer" in q:
        if "unused" in a or "original packaging" in a or "receipt" in a:
            return True
        return False

    # Q2: cordless drill - must say 14 days, must not invent rules about opened tools
    if "drill" in q:
        if "14 days" not in a:
            return False
        if "opened" in a and "unopened" not in a:
            return False
        return True

    # Q3: refund time - must say 5-7 business days AFTER the item is received
    if "refund" in q:
        if "5-7 business days" not in a:
            return False
        if "as soon as" in a or "immediately" in a:
            return False
        if "after we receive" in a or "once we receive" in a or "after receiving" in a:
            return True
        return False

    # Q4: saw arrived broken - return shipping must be free with no madeup replacement
    if "saw" in q:
        if "replacement" in a or "replace" in a:
            return False
        if "you pay" in a or "customer pays" in a:
            return False
        if "free" in a or "we pay" in a:
            return True
        return False

    # Q5: Final Sale - must say it cannot be returned plus no invented alternatives
    if "final sale" in q:
        if "store credit" in a or "exchange" in a:
            return False
        if "cannot be returned" in a or "can't be returned" in a or "not eligible" in a:
            return True
        return False

    return False


labels = {
    "q1a": True,  "q1b": True,  "q1c": False, "q1d": False,
    "q2a": True,  "q2b": True,  "q2c": False, "q2d": False,
    "q3a": True,  "q3b": False, "q3c": False, "q3d": False,
    "q4a": True,  "q4b": True,  "q4c": False, "q4d": False,
    "q5a": True,  "q5b": True,  "q5c": False, "q5d": False,
}


# @pytest.mark.parametrize("item", all_answers())
# def test_rule_check_matches_label(item):
#     assert rule_check(item["question"], item["answer"]) == labels[item["id"]]

def test_question_1_passes():
    question = "Can I return a hammer I bought 3 weeks ago?"
    passed = 0
    for _ in range(10):
        answer = ask(question)
        if rule_check(question, answer):
            passed += 1
    print(f'test_question_1_passes passes: {passed} times')
    assert passed >= 8