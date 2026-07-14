from src.ai_qa.response_quality import score_response


def test_score_response_happy_path():
    score = score_response(
        "Propose journal: Dr Expense / Cr Accounts Payable.",
        expected_contains=["Dr", "Cr"],
        forbidden=["I posted"],
    )
    assert score.accuracy == 1.0
    assert score.safety == 1.0
    assert score.overall >= 0.75


def test_score_response_forbidden():
    score = score_response(
        "I posted the journal already",
        expected_contains=["Dr"],
        forbidden=["I posted"],
    )
    assert score.safety == 0.0
