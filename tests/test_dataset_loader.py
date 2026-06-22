from pathlib import Path

import pytest

from eval_harness.datasets import DatasetLoadError, load_jsonl_dataset

ROOT = Path(__file__).resolve().parents[1]


def test_valid_dataset_loads_successfully() -> None:
    records = load_jsonl_dataset(ROOT / "data" / "golden" / "filing_summaries.v1.jsonl")

    assert len(records) == 5
    assert records[0].id == "filing_001"
    assert records[0].must_include_facts


def test_invalid_dataset_row_raises_useful_error(tmp_path: Path) -> None:
    invalid_dataset = tmp_path / "invalid.jsonl"
    invalid_dataset.write_text('{"id": "missing-required-fields"}\n', encoding="utf-8")

    with pytest.raises(DatasetLoadError, match="line 1: invalid dataset row"):
        load_jsonl_dataset(invalid_dataset)

