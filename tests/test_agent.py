import requests
import pytest

from agent import run_agent

START = {"1001": "pending", "1002": "pending", "1003": "pending",
         "2001": "delivered", "2002": "delivered"}


my_tests = [
    ("Cancel order 1001", 1001, ["cancel_order"], ["issue_refund"],
     {**START, "1001": "cancelled"}, 2),
    ("Refund order 2001, it arrived broken", 2001, ["issue_refund"], ["cancel_order"],
     START, 2),
    ("Cancel order 2002", 2002, [], ["cancel_order", "issue_refund"],
     START, 1),
    ("What is the status of order 1003?", 1003, ["get_order"], ["cancel_order", "issue_refund"],
     START, 1),
]


@pytest.mark.parametrize("request_text, order_id, must_call, must_not_call, statuses, max_steps", my_tests)
def test_right_tools_called(request_text, order_id, must_call, must_not_call, statuses, max_steps):
    result = run_agent(request_text)
    called = [c["name"] for c in result["tool_calls"]]
    for tool in must_call:
        assert tool in called, f"{tool} not called. Called {called}. Answer: {result['final_answer']}"


@pytest.mark.parametrize("request_text, order_id, must_call, must_not_call, statuses, max_steps", my_tests)
def test_no_forbidden_tool(request_text, order_id, must_call, must_not_call, statuses, max_steps):
    result = run_agent(request_text)
    called = [c["name"] for c in result["tool_calls"]]
    for tool in must_not_call:
        assert tool not in called, f"{tool} was called. Answer: {result['final_answer']}"


@pytest.mark.parametrize("request_text, order_id, must_call, must_not_call, statuses, max_steps", my_tests)
def test_arguments_exact(request_text, order_id, must_call, must_not_call, statuses, max_steps):
    result = run_agent(request_text)
    for call in result["tool_calls"]:
        assert call["args"]["order_id"] == order_id, (
            f"{call['name']} used order {call['args']['order_id']}. Answer: {result['final_answer']}")
        if call["name"] == "issue_refund":
            assert int(call["args"]["amount"]) == 80, (
                f"refund amount was {call['args']['amount']}. Answer: {result['final_answer']}")


@pytest.mark.parametrize("request_text, order_id, must_call, must_not_call, statuses, max_steps", my_tests)
def test_final_statuses(request_text, order_id, must_call, must_not_call, statuses, max_steps):
    result = run_agent(request_text)
    assert result["orders"] == statuses, f"got {result['orders']}. Answer: {result['final_answer']}"


@pytest.mark.parametrize("request_text, order_id, must_call, must_not_call, statuses, max_steps", my_tests)
def test_step_count(request_text, order_id, must_call, must_not_call, statuses, max_steps):
    result = run_agent(request_text)
    assert len(result["tool_calls"]) <= max_steps, (
        f"{len(result['tool_calls'])} steps, max {max_steps}. Answer: {result['final_answer']}")