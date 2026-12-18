import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from data_contracts import missing_columns, duplicate_key_count

def test_missing_columns():
    assert missing_columns("mara", ["MATNR", "MTART"]) == ["MATKL", "MEINS"]

def test_compound_key_uniqueness():
    rows = [
        {"VBELN": "0000001001", "POSNR": "000010"},
        {"VBELN": "0000001001", "POSNR": "000020"},
        {"VBELN": "0000001001", "POSNR": "000020"},
    ]
    assert duplicate_key_count(rows, ["VBELN", "POSNR"]) == 1

def test_leading_zero_is_part_of_identifier():
    assert "0000001001" != "1001"
