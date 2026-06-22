import json
from collections.abc import Iterator
from pathlib import Path

from pydantic import ValidationError

from eval_harness.schemas import GoldenExample


class DatasetLoadError(ValueError):
    pass


def iter_jsonl_dataset(path: str | Path) -> Iterator[GoldenExample]:
    dataset_path = Path(path)
    if not dataset_path.exists():
        raise FileNotFoundError(f"Dataset file not found: {dataset_path}")

    with dataset_path.open("r", encoding="utf-8") as handle:
        for line_number, raw_line in enumerate(handle, start=1):
            line = raw_line.strip()
            if not line:
                continue

            try:
                payload = json.loads(line)
            except json.JSONDecodeError as exc:
                raise DatasetLoadError(
                    f"{dataset_path}: line {line_number}: invalid JSON: {exc.msg}"
                ) from exc

            try:
                yield GoldenExample.model_validate(payload)
            except ValidationError as exc:
                raise DatasetLoadError(
                    f"{dataset_path}: line {line_number}: invalid dataset row: {exc}"
                ) from exc


def load_jsonl_dataset(path: str | Path) -> list[GoldenExample]:
    records = list(iter_jsonl_dataset(path))
    if not records:
        raise DatasetLoadError(f"{Path(path)}: no dataset rows found")
    return records

