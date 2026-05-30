from __future__ import annotations
from dataclasses import dataclass, field
from pybeginner.models.exercise import Exercise
from pybeginner.tools.code_runner import run_code, RunResult
from pybeginner.core.diagnosis import diagnose_submission, Diagnosis
import textwrap


@dataclass
class EvaluationResult:
    passed: bool
    score: float
    public_test_results: list[dict] = field(default_factory=list)
    hidden_test_summary: dict = field(default_factory=dict)
    error_type: str | None = None
    suspected_weak_concepts: list[str] = field(default_factory=list)
    feedback: str = ""
    next_hint_level: int = 0
    stdout: str = ""
    stderr: str = ""


def evaluate(exercise: Exercise, submitted_code: str, current_hint_level: int = 0) -> EvaluationResult:
    run = run_code(submitted_code)

    if run.blocked:
        return EvaluationResult(
            passed=False, score=0.0,
            error_type="BlockedCode",
            feedback=f"代码包含不允许的操作：{run.blocked_reason}",
            next_hint_level=current_hint_level,
        )

    if run.timed_out:
        return EvaluationResult(
            passed=False, score=0.0,
            error_type="TimeoutError",
            suspected_weak_concepts=["loops_for", "loops_while"],
            feedback="代码执行超时，可能存在无限循环。请检查循环终止条件。",
            next_hint_level=min(current_hint_level + 1, len(exercise.hints) - 1),
            stderr=run.stderr,
        )

    if run.exit_code != 0:
        diagnosis = diagnose_submission(exercise, submitted_code, [], run.stderr)
        return EvaluationResult(
            passed=False, score=0.0,
            error_type=diagnosis.error_type,
            suspected_weak_concepts=diagnosis.weak_concepts,
            feedback=diagnosis.feedback,
            next_hint_level=min(current_hint_level + 1, len(exercise.hints) - 1),
            stdout=run.stdout,
            stderr=run.stderr,
        )

    # Run public tests
    public_results = _run_tests(exercise.public_tests, submitted_code, run.stdout, hidden=False)
    hidden_results = _run_tests(exercise.hidden_tests, submitted_code, run.stdout, hidden=True)

    all_results = public_results + hidden_results
    passed_count = sum(1 for r in all_results if r["passed"])
    total = len(all_results) if all_results else 1
    score = passed_count / total

    passed = score >= 1.0
    failed_tests = [r for r in public_results if not r["passed"]]

    diagnosis = diagnose_submission(exercise, submitted_code, failed_tests, run.stderr)

    hidden_summary = {
        "total": len(hidden_results),
        "passed": sum(1 for r in hidden_results if r["passed"]),
    }

    next_hint = current_hint_level
    if not passed:
        next_hint = min(current_hint_level + 1, len(exercise.hints) - 1)

    return EvaluationResult(
        passed=passed,
        score=score,
        public_test_results=public_results,
        hidden_test_summary=hidden_summary,
        error_type=diagnosis.error_type,
        suspected_weak_concepts=diagnosis.weak_concepts if not passed else [],
        feedback=diagnosis.feedback if not passed else "所有测试通过！",
        next_hint_level=next_hint,
        stdout=run.stdout,
        stderr=run.stderr,
    )


def _run_tests(tests: list[str], code: str, output: str, hidden: bool) -> list[dict]:
    results = []
    for i, test_expr in enumerate(tests):
        try:
            # Build a namespace with the submitted code's globals + output variable
            ns: dict = {"output": output}
            exec(compile(code, "<solution>", "exec"), ns)  # noqa: S102
            exec(compile(test_expr, "<test>", "exec"), ns)  # noqa: S102
            results.append({"index": i, "passed": True, "hidden": hidden})
        except AssertionError as e:
            msg = str(e) or "AssertionError"
            results.append({"index": i, "passed": False, "hidden": hidden, "message": msg if not hidden else "hidden"})
        except Exception as e:
            msg = f"{type(e).__name__}: {e}"
            results.append({"index": i, "passed": False, "hidden": hidden, "message": msg if not hidden else "hidden"})
    return results
