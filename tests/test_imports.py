def test_package_imports() -> None:
    import eval_harness
    from eval_harness.datasets import load_jsonl_dataset
    from eval_harness.evaluators import DeterministicEvaluator
    from eval_harness.model_clients import FakeModelClient

    assert eval_harness.__version__
    assert load_jsonl_dataset
    assert DeterministicEvaluator
    assert FakeModelClient

