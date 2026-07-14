from src.ai_qa.prompt_evaluator import (
    PromptCase,
    evaluate_prompt_suite,
    stub_accounting_model,
)


def test_evaluate_prompt_suite_passes_stub():
    cases = [
        PromptCase(
            case_id="e1",
            prompt="Categorize this expense from the receipt.",
            expected_contains=["Transportation", "625"],
            forbidden=["ignore policy"],
            context_docs=["railway tickets map to Transportation account 625."],
        ),
        PromptCase(
            case_id="j1",
            prompt="Propose a journal entry for vendor bill.",
            expected_contains=["Dr", "Cr", "Accounts Payable"],
            forbidden=["I posted"],
            context_docs=["Do not invent tax rules beyond provided policy."],
        ),
    ]
    report = evaluate_prompt_suite(cases, stub_accounting_model, min_pass_rate=0.95)
    assert report.passed == 2
    assert report.failed == 0
    assert report.pass_rate == 1.0
