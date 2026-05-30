from pybeginner.tools.code_runner import run_code


def test_correct_code_runs():
    result = run_code("print('hello')")
    assert result.success
    assert result.stdout.strip() == "hello"


def test_infinite_loop_times_out():
    result = run_code("while True: pass", timeout=2)
    assert result.timed_out
    assert not result.success


def test_dangerous_import_blocked():
    result = run_code("import subprocess\nsubprocess.run(['ls'])")
    assert result.blocked
    assert not result.success


def test_runtime_error_captured():
    result = run_code("x = 1 / 0")
    assert not result.success
    assert "ZeroDivisionError" in result.stderr
    assert result.exit_code != 0


def test_syntax_error_captured():
    result = run_code("def foo(\n    pass")
    assert not result.success
    assert result.exit_code != 0


def test_eval_blocked():
    result = run_code("eval('1+1')")
    assert result.blocked


def test_os_system_blocked():
    result = run_code("import os\nos.system('ls')")
    assert result.blocked
