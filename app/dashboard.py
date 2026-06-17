import json
from pathlib import Path

import pandas as pd
import streamlit as st

from eval_harness.config import get_config


def load_latest_run(sample_runs_dir: Path) -> tuple[Path | None, pd.DataFrame]:
    candidates = sorted(
        sample_runs_dir.glob("*.jsonl"),
        key=lambda path: path.stat().st_mtime,
        reverse=True,
    )
    if not candidates:
        return None, pd.DataFrame()

    rows = []
    with candidates[0].open("r", encoding="utf-8") as handle:
        for line in handle:
            if line.strip():
                rows.append(json.loads(line))
    return candidates[0], pd.DataFrame(rows)


st.set_page_config(page_title="AI Eval Harness", layout="wide")
st.title("AI Eval Harness")
st.caption("Local MVP dashboard placeholder")

config = get_config()
run_path, results = load_latest_run(config.sample_runs_dir)

if results.empty:
    st.info("No sample run found. Run `make run-fake-eval` to create local results.")
else:
    passed_count = int(results["passed"].sum())
    average_score = float(results["score"].mean())

    col1, col2, col3 = st.columns(3)
    col1.metric("Examples", len(results))
    col2.metric("Passed", passed_count)
    col3.metric("Average score", f"{average_score:.2f}")

    st.subheader("Latest sample run")
    st.caption(str(run_path))
    st.dataframe(
        results[
            [
                "example_id",
                "model_name",
                "score",
                "passed",
                "required_facts_missing",
                "prohibited_claims_found",
            ]
        ],
        use_container_width=True,
        hide_index=True,
    )

st.subheader("Planned dashboard views")
st.write(
    "Future versions will add run comparison, failure analysis, rubric review, "
    "and regression gate status. Phase 1 reads local JSONL artifacts only."
)

