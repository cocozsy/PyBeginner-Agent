from __future__ import annotations
import subprocess
import sys
import tempfile
import os
import re
from dataclasses import dataclass

_TIMEOUT_SECONDS = 3

_BLOCKED_PATTERNS = [
    r"\bos\.system\b",
    r"\bsubprocess\b",
    r"\bsocket\b",
    r"\beval\s*\(",
    r"\bexec\s*\(",
    r"__import__\s*\(",
    r"\bshutil\.rmtree\b",
    r"\bos\.remove\b",
    r"\bos\.unlink\b",
]

_BLOCKED_IMPORTS = {"subprocess", "socket", "shutil", "ctypes", "multiprocessing"}


@dataclass
class RunResult:
    stdout: str
    stderr: str
    exit_code: int
    timed_out: bool
    blocked: bool
    blocked_reason: str = ""

    @property
    def success(self) -> bool:
        return not self.timed_out and not self.blocked and self.exit_code == 0


def _check_dangerous(code: str) -> str | None:
    for pattern in _BLOCKED_PATTERNS:
        if re.search(pattern, code):
            return f"检测到不允许的操作：{pattern}"
    # Check import statements
    import_re = re.findall(r"^\s*import\s+([\w,\s]+)", code, re.MULTILINE)
    from_re = re.findall(r"^\s*from\s+(\w+)\s+import", code, re.MULTILINE)
    all_imports = [m.strip() for group in import_re for m in group.split(",")]
    all_imports += from_re
    for imp in all_imports:
        if imp in _BLOCKED_IMPORTS:
            return f"不允许导入模块：{imp}"
    return None


def run_code(code: str, timeout: int = _TIMEOUT_SECONDS) -> RunResult:
    blocked_reason = _check_dangerous(code)
    if blocked_reason:
        return RunResult(stdout="", stderr="", exit_code=1, timed_out=False, blocked=True, blocked_reason=blocked_reason)

    with tempfile.TemporaryDirectory() as tmpdir:
        script_path = os.path.join(tmpdir, "solution.py")
        with open(script_path, "w", encoding="utf-8") as f:
            f.write(code)

        try:
            result = subprocess.run(
                [sys.executable, script_path],
                capture_output=True,
                text=True,
                timeout=timeout,
                cwd=tmpdir,
            )
            return RunResult(
                stdout=result.stdout,
                stderr=result.stderr,
                exit_code=result.returncode,
                timed_out=False,
                blocked=False,
            )
        except subprocess.TimeoutExpired:
            return RunResult(stdout="", stderr="代码执行超时（超过3秒），可能存在无限循环。", exit_code=1, timed_out=True, blocked=False)
