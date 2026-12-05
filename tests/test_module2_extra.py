"""Our own extra tests for Module 2 (the locked tests are in test_module2.py)."""

import uuid
from pathlib import Path

import chromadb
import pytest

import build_index
import handbook_search

HANDBOOK = Path(__file__).parent.parent / "handbook" / "finance-policy.md"


def test_the_last_rule_runs_to_the_end_of_the_handbook():
    text = "### **FIN-001 Meals**\n\nMeal text.\n\n### **AUTO-001 Routine small claims**\n\nLast rule text.  \n"
    rules = build_index.split_into_rules(text)
    assert [r["rule_id"] for r in rules] == ["FIN-001", "AUTO-001"]
    assert rules[0]["text"] == "Meal text."
    assert rules[1]["text"] == "Last rule text."
    assert rules[1]["full_content"] == "AUTO-001 Routine small claims\n\nLast rule text."


def test_a_heading_with_no_valid_rule_id_is_skipped():
    text = "# Title\n\nIntro.\n\n### **Notes on claims**\n\nNo ID here.\n\n### **FIN-003 Submission deadline**\n\nThirty days."
    rules = build_index.split_into_rules(text)
    assert [r["rule_id"] for r in rules] == ["FIN-003"]
    assert rules[0]["text"] == "Thirty days."


def test_no_rule_text_holds_another_rule_heading():
    rules = build_index.split_into_rules(build_index.clean_markdown(HANDBOOK.read_text(encoding="utf-8")))
    for rule in rules:
        assert not build_index.RULE_ID_PATTERN.search(rule["text"]), rule["rule_id"]


def test_no_ids_or_no_passages_give_an_empty_list():
    assert handbook_search.found_rule_ids("No rule named here.", [{"rule_id": "FIN-001"}]) == []
    assert handbook_search.found_rule_ids("See FIN-001.", []) == []


def test_order_is_the_order_the_reply_first_names_them():
    passages = [{"rule_id": "FIN-001"}, {"rule_id": "FIN-007"}]
    assert handbook_search.found_rule_ids("FIN-007, then FIN-001, then FIN-007 again.", passages) == ["FIN-007", "FIN-001"]


def test_lower_case_ids_are_not_matched():
    assert handbook_search.found_rule_ids("see fin-001", [{"rule_id": "FIN-001"}]) == []


def test_a_missing_index_is_not_hidden(monkeypatch, tmp_path):
    monkeypatch.setattr(handbook_search, "CHROMA_DATA_DIR", tmp_path / "no_index_here")
    monkeypatch.setattr(handbook_search, "embed_question", lambda question: [1.0, 0.0])
    with pytest.raises(FileNotFoundError, match="uv run build_index.py"):
        handbook_search.search("meal limit")


def test_an_opposite_vector_scores_zero_not_below(monkeypatch):
    collection = chromadb.EphemeralClient(settings=chromadb.Settings(anonymized_telemetry=False)).create_collection(
        name=f"extra-{uuid.uuid4().hex[:8]}", metadata={"hnsw:space": "cosine"})
    collection.add(ids=["FIN-001"], embeddings=[[1.0, 0.0]],
                   metadatas=[{"rule_id": "FIN-001", "title": "Meals", "text": "t", "source": "s"}])
    monkeypatch.setattr(handbook_search, "open_collection", lambda: collection)
    monkeypatch.setattr(handbook_search, "embed_question", lambda question: [-1.0, 0.0])
    passages = handbook_search.search("anything")
    assert passages[0]["score"] == 0.0
