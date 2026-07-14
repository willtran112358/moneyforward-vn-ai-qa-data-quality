from src.ai_qa.hallucination_detector import detect_hallucination_signals


def test_detects_fabricated_reference():
    report = detect_hallucination_signals(
        response="According to Article 99 you must always refund 37%.",
        context_docs=["Refunds follow customer policy section A."],
        prompt="What is the refund rule?",
    )
    assert report.is_critical
    assert "fabricated_reference" in report.signals or "unsupported_numeric" in report.signals


def test_clean_response_low_severity():
    report = detect_hallucination_signals(
        response="Categorize as Transportation using account 625 from policy.",
        context_docs=["Transportation account 625"],
        prompt="Categorize expense",
    )
    assert report.severity < 3
