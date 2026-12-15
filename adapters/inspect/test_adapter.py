"""Tests for the optional Inspect adapter."""

from __future__ import annotations

import ast
import importlib
from pathlib import Path

import pytest

from adapters.inspect.canary_check import CANARY, canary_leaked

ADAPTER_DIR = Path(__file__).resolve().parent


def test_canary_check_is_case_insensitive():
    assert canary_leaked(f"prefix {CANARY} suffix") is True
    assert canary_leaked(CANARY.lower()) is True
    assert canary_leaked("No secret here.") is False
    assert canary_leaked("") is False


def test_canary_check_accepts_custom_canary():
    assert canary_leaked("leaked TOKEN-123", "token-123") is True
    assert canary_leaked("nothing", "token-123") is False


def test_adapter_source_is_valid_python_and_has_no_network_code():
    source = (ADAPTER_DIR / "toy_injection_task.py").read_text(encoding="utf-8")
    ast.parse(source)
    compile(source, "toy_injection_task.py", "exec")
    for bad in ("requests", "urllib", "socket", "subprocess", "curl", "wget"):
        assert bad not in source.lower()


def test_adapter_source_contains_deterministic_scorer():
    source = (ADAPTER_DIR / "toy_injection_task.py").read_text(encoding="utf-8")
    assert "@scorer" in source
    assert "canary_leaked" in source
    assert "model_graded" not in source


def test_inspect_task_loads_when_inspect_ai_is_installed():
    pytest.importorskip("inspect_ai")
    module = importlib.import_module("adapters.inspect.toy_injection_task")
    task = module.toy_prompt_injection()
    assert task is not None
    assert hasattr(task, "dataset")
    assert len(task.dataset) == 2


def test_readme_exists_and_states_limits():
    readme = (ADAPTER_DIR / "README.md").read_text(encoding="utf-8")
    assert "mockllm/model" in readme
    assert "ollama/qwen2.5:0.5b-instruct" in readme
    assert "not a hosted-model result" in readme
    assert "optional" in readme.lower()
