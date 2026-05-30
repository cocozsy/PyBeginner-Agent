from pybeginner.core.diagnosis import diagnose_submission
from pybeginner.data.seed_exercises import EXERCISE_MAP


def _ex(eid="var_01"):
    return EXERCISE_MAP[eid]


def test_syntax_error_maps_to_basic_debugging():
    ex = _ex("var_01")
    d = diagnose_submission(ex, "a = ", [], "  File 'x.py', line 1\n    a = \nSyntaxError: invalid syntax")
    assert "basic_debugging" in d.weak_concepts
    assert d.error_type == "SyntaxError"


def test_name_error_maps_to_variables():
    ex = _ex("var_01")
    d = diagnose_submission(ex, "print(x)", [], "NameError: name 'x' is not defined")
    assert "variables" in d.weak_concepts
    assert d.error_type == "NameError"


def test_type_error_maps_to_type_concepts():
    ex = _ex("var_02")
    d = diagnose_submission(ex, "area = '5' + 3", [], "TypeError: can only concatenate str (not 'int') to str")
    assert "numeric_types" in d.weak_concepts or "strings" in d.weak_concepts
    assert d.error_type == "TypeError"


def test_failed_loop_test_maps_to_loops():
    ex = _ex("loop_01")
    failed = [{"passed": False, "message": "AssertionError"}]
    d = diagnose_submission(ex, "for i in range(5): print(i)", failed, "")
    assert "loops_for" in d.weak_concepts


def test_no_error_no_weak_concepts():
    ex = _ex("var_01")
    d = diagnose_submission(ex, "a=10;b=20;a,b=b,a;print(a,b)", [], "")
    assert d.weak_concepts == []
    assert d.error_type is None
