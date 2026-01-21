# tests/test_utils.py
import pytest
from src.utils import sanitize_filename, validate_date, build_folder_name

def test_sanitize_filename():
    assert sanitize_filename("原神/星穹铁道") == "原神_星穹铁道"
    assert sanitize_filename("  微信: ") == "微信_"
    assert sanitize_filename("合法名称") == "合法名称"

def test_validate_date():
    assert validate_date("2025-01-20") is True
    assert validate_date("2025/01/20") is False
    assert validate_date("") is False
    assert validate_date("2025-13-01") is False

def test_build_folder_name():
    assert build_folder_name("原神", "2025-01-20") == "原神_2025-01-20"
    assert build_folder_name("", "2025-01-20") is None
    assert build_folder_name("崩坏3", "2025/01/20") is None
    assert build_folder_name("Genshin/Impact", "2025-01-20") == "Genshin_Impact_2025-01-20"