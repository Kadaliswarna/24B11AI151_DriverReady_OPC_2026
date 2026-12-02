import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

# tools.py initializes the Groq client and requires a key; set a dummy value
# for import-time tests. These tests do not make network/API calls.
import os
os.environ.setdefault("GROQ_API_KEY", "test-key")

from tools import SUPPLIERS, recommend_supplier, find_suppliers


def test_supplier_csv_loaded():
    assert len(SUPPLIERS) >= 1


def test_rice_recommendation_respects_moq():
    result = recommend_supplier("rice", 25, "kg")
    assert result is not None
    assert result["moq"] <= 25
    assert result["supplier_id"] == "S002"


def test_tomato_recommendation_respects_moq():
    result = recommend_supplier("tomato", 10, "kg")
    assert result is not None
    assert result["moq"] <= 10
    assert result["supplier_id"] == "S009"


def test_unknown_item_has_no_supplier():
    assert recommend_supplier("potato", 10, "kg") is None
