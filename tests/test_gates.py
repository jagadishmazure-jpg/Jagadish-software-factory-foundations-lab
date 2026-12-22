import pytest
from factory_foundations.gates import EvaluationGate
def test_pass(): assert EvaluationGate("q",0.8).evaluate(0.9,"report").allowed
def test_exact(): assert EvaluationGate("q",0.8).evaluate(0.8,"report").allowed
def test_reject(): assert not EvaluationGate("q",0.8).evaluate(0.7,"report").allowed
def test_bypass(): assert not EvaluationGate("q",0.8).bypass().allowed
def test_bypass_reason(): assert not EvaluationGate("q",0.8).bypass(reason="urgent").allowed
def test_no_evidence(): assert not EvaluationGate("q",0.8).evaluate(0.99).allowed
def test_bad_score(): assert not EvaluationGate("q",0.8).evaluate(2,"report").allowed
def test_override_no_approver(): assert not EvaluationGate("q",0.8).override(0.9,"","ok").allowed
def test_override_no_reason(): assert not EvaluationGate("q",0.8).override(0.9,"lead","").allowed
def test_override_low(): assert not EvaluationGate("q",0.8).override(0.5,"lead","ship").allowed
def test_override_ok(): assert EvaluationGate("q",0.8).override(0.9,"lead","reviewed").allowed
def test_history():
    g=EvaluationGate("q",0.8); g.evaluate(0.9,"r"); g.bypass(); assert len(g.history)==2
def test_bad_threshold():
    with pytest.raises(ValueError): EvaluationGate("q",2)
