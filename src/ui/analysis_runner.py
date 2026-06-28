"""Shared analysis helpers for the Streamlit UI."""

from __future__ import annotations

from collections.abc import Callable

import pandas as pd

from src.ai.review_assistant import ReviewAssistant


AI_COLUMN_MAPPING = {
    "AI_reason": "AI_ReasonSuggestion",
    "AI_confidence": "AI_Confidence",
    "AI_comment_standardized": "AI_CommentStandardized",
    "AI_rationale_short": "AI_RationaleShort",
    "AI_model_version": "AI_ModelVersion",
}


def map_ai_result_columns(ai_df: pd.DataFrame) -> pd.DataFrame:
    """Map assistant result fields to the UI's displayed AI_* column names."""
    mapped = ai_df.copy()
    old_columns: list[str] = []
    for old_col, new_col in AI_COLUMN_MAPPING.items():
        if old_col in mapped.columns:
            mapped.loc[:, new_col] = mapped[old_col].to_numpy()
            old_columns.append(old_col)

    if old_columns:
        mapped = mapped.drop(columns=old_columns)
    return mapped


def analyze_review_rows(
    df_sample: pd.DataFrame,
    *,
    offline_demo: bool,
    lm_studio_url: str = "http://127.0.0.1:1234/v1",
    progress_callback: Callable[[int, int], None] | None = None,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Analyze selected rows and return display-ready result frames."""
    review_assistant = ReviewAssistant(
        lm_studio_url=lm_studio_url,
        sop_index_dir="data/embeddings",
        enable_rag=not offline_demo,
        offline_demo=offline_demo,
    )

    ai_results = []
    total_rows = len(df_sample)
    for idx, (_, row) in enumerate(df_sample.iterrows(), start=1):
        if progress_callback is not None:
            progress_callback(idx, total_rows)
        ai_results.append(review_assistant.infer_reason(row))

    ai_df = map_ai_result_columns(pd.DataFrame(ai_results, index=df_sample.index))
    df_with_ai = pd.concat([df_sample, ai_df], axis=1)
    return df_with_ai, ai_df
