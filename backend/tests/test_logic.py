
from app import analyze

def test_refund_rule():
    cat, pr, _, _ = analyze("I need refund asap")
    assert cat == "Billing"
    assert pr == "P1"

def test_technical_down():
    cat, pr, _, _ = analyze("server is down")
    assert cat == "Technical"
    assert pr == "P0"
