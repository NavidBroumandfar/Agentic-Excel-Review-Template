"""Deterministic offline AI suggestions for public demos and CI."""

from __future__ import annotations

import re
from typing import Any, Mapping

import pandas as pd


COMMENT_COLUMNS = ("Site Review", "Comment", "Review Comment", "ReviewComment")

RULES = (
    (
        "logistics",
        ("delay", "delivery", "shipment", "late"),
        "Investigate logistics follow-up",
        0.82,
        "Delivery or timing language indicates a follow-up workflow.",
    ),
    (
        "fulfillment",
        ("incorrect", "replacement", "item", "order"),
        "Verify fulfillment correction",
        0.84,
        "Fulfillment language indicates a replacement or correction workflow.",
    ),
    (
        "finance",
        ("billing", "credit", "invoice", "charge", "discrepancy"),
        "Confirm finance resolution",
        0.86,
        "Billing language indicates a finance review or closure workflow.",
    ),
    (
        "quality",
        ("quality", "qa", "defect", "concern", "inspection"),
        "Route to quality assurance review",
        0.81,
        "Quality language indicates a QA triage workflow.",
    ),
    (
        "operations",
        ("process", "improvement", "operations", "workflow"),
        "Log process improvement candidate",
        0.78,
        "Operations language indicates a process-improvement workflow.",
    ),
)


def extract_review_comment(row: pd.Series | Mapping[str, Any]) -> str:
    """Return the first non-empty review comment from known synthetic columns."""
    for col_name in COMMENT_COLUMNS:
        if col_name in row:
            value = str(row.get(col_name, "")).strip()
            if value and value.lower() not in {"nan", "none"}:
                return value
    return ""


def _standardize_comment(comment: str) -> str:
    cleaned = re.sub(r"\s+", " ", comment).strip()
    if not cleaned:
        return ""
    if cleaned[-1] not in ".!?":
        cleaned = f"{cleaned}."
    return cleaned[:240]


def generate_offline_ai_review(row: pd.Series | Mapping[str, Any]) -> dict[str, Any]:
    """
    Generate stable synthetic AI_* values without LM Studio, RAG, or network calls.

    This is intentionally rule-based so demos and CI can verify the full output
    shape while making no claims about real model quality.
    """
    comment = extract_review_comment(row)
    if not comment:
        return {
            "AI_reason": "No comment provided",
            "AI_confidence": 0.0,
            "AI_comment_standardized": "",
            "AI_rationale_short": "No comment to analyze",
            "AI_model_version": "OfflineDemo-v1",
        }

    normalized = comment.lower()
    for label, keywords, action, confidence, rationale in RULES:
        if any(keyword in normalized for keyword in keywords):
            return {
                "AI_reason": action,
                "AI_confidence": confidence,
                "AI_comment_standardized": _standardize_comment(comment),
                "AI_rationale_short": f"Offline demo rule matched: {label}. {rationale}",
                "AI_model_version": "OfflineDemo-v1",
            }

    return {
        "AI_reason": "Review comment and assign owner",
        "AI_confidence": 0.72,
        "AI_comment_standardized": _standardize_comment(comment),
        "AI_rationale_short": "Offline demo fallback: comment needs human triage.",
        "AI_model_version": "OfflineDemo-v1",
    }
