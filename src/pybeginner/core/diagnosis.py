from __future__ import annotations
from dataclasses import dataclass, field
from pybeginner.models.exercise import Exercise


@dataclass
class Diagnosis:
    weak_concepts: list[str] = field(default_factory=list)
    error_type: str | None = None
    error_message: str = ""
    feedback: str = ""


# Maps Python error class names to concept IDs
_ERROR_CONCEPT_MAP: dict[str, list[str]] = {
    "SyntaxError": ["basic_debugging"],
    "IndentationError": ["basic_debugging", "conditionals"],
    "NameError": ["variables"],
    "TypeError": ["numeric_types", "strings"],
    "IndexError": ["lists"],
    "KeyError": ["dictionaries"],
    "AttributeError": ["variables"],
    "ZeroDivisionError": ["numeric_types"],
    "RecursionError": ["functions"],
    "StopIteration": ["loops_for"],
    "ValueError": ["numeric_types", "strings"],
}

_LOOP_BOUNDARY_KEYWORDS = ["off_by_one", "AssertionError"]


def diagnose_submission(
    exercise: Exercise,
    code: str,
    test_results: list[dict],
    stderr: str,
) -> Diagnosis:
    weak: list[str] = []
    error_type: str | None = None
    error_message = ""

    if stderr:
        for err_class, concepts in _ERROR_CONCEPT_MAP.items():
            if err_class in stderr:
                error_type = err_class
                weak.extend(concepts)
                error_message = stderr.strip().splitlines()[-1] if stderr.strip() else ""
                break

    failed_tests = [t for t in test_results if not t.get("passed", True)]
    if failed_tests:
        for t in failed_tests:
            msg = t.get("message", "")
            if "off_by_one" in msg or ("loops_for" in exercise.concept_ids and "AssertionError" in msg):
                for c in ["loops_for", "lists", "simple_algorithms"]:
                    if c in exercise.concept_ids and c not in weak:
                        weak.append(c)

    # Always include exercise concepts that are weak
    for c in exercise.concept_ids:
        if c not in weak and (error_type or failed_tests):
            weak.append(c)

    # Deduplicate while preserving order
    seen: set[str] = set()
    deduped: list[str] = []
    for c in weak:
        if c not in seen:
            seen.add(c)
            deduped.append(c)

    feedback = _build_feedback(error_type, error_message, failed_tests)
    return Diagnosis(weak_concepts=deduped, error_type=error_type, error_message=error_message, feedback=feedback)


def _build_feedback(error_type: str | None, error_message: str, failed_tests: list[dict]) -> str:
    if error_type == "SyntaxError":
        return f"代码存在语法错误：{error_message}。请检查括号、冒号和缩进。"
    if error_type == "IndentationError":
        return "缩进错误：Python 对缩进非常敏感，请确保每个代码块的缩进一致（推荐使用 4 个空格）。"
    if error_type == "NameError":
        return f"变量未定义：{error_message}。请检查变量名是否拼写正确，是否在使用前已赋值。"
    if error_type == "TypeError":
        return f"类型错误：{error_message}。请检查操作的数据类型是否匹配。"
    if error_type == "IndexError":
        return "索引越界：访问了列表中不存在的位置，请检查索引范围。"
    if failed_tests:
        return f"有 {len(failed_tests)} 个测试未通过，请检查逻辑是否正确。"
    return "代码运行正常，但结果不符合预期，请仔细检查算法逻辑。"
