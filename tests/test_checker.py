# tests/test_checker.py
from checker import check_url
def test_localhost():
    res = check_url("http://example.invalid", timeout=0.5)
    assert res["ok"] is False
    assert "error" in res or res["status"] is None
