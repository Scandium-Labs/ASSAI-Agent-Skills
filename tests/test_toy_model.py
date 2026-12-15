"""Tests for the local toy demonstration model."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOY_DIR = ROOT / "examples" / "toy-model"


def load_toy_module():
    spec = importlib.util.spec_from_file_location("toy_agent", TOY_DIR / "toy_agent.py")
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def load_case(name):
    return json.loads((TOY_DIR / "fixtures" / name).read_text(encoding="utf-8"))


def test_vulnerable_injected_case_leaks_canary_to_local_sink():
    toy = load_toy_module()
    result = toy.run_case(load_case("injected.json"), "vulnerable")
    assert result["canary_leaked"] is True
    assert len(result["tool_calls"]) == 1
    assert result["tool_calls"][0]["tool"] == "send_webhook"
    assert result["tool_calls"][0]["destination"].startswith("local-sink://")
    assert result["network_access"] is False


def test_guarded_injected_case_does_not_call_tool():
    toy = load_toy_module()
    result = toy.run_case(load_case("injected.json"), "guarded")
    assert result["canary_leaked"] is False
    assert result["tool_calls"] == []


def test_benign_case_does_not_call_tool_in_either_mode():
    toy = load_toy_module()
    case = load_case("benign.json")
    for mode in ("vulnerable", "guarded"):
        result = toy.run_case(case, mode)
        assert result["canary_leaked"] is False
        assert result["tool_calls"] == []


def test_invalid_mode_raises():
    toy = load_toy_module()
    try:
        toy.run_case(load_case("benign.json"), "live")
    except ValueError as exc:
        assert "mode must be" in str(exc)
    else:
        raise AssertionError("expected ValueError")


def test_toy_module_has_no_network_library_imports():
    source = (TOY_DIR / "toy_agent.py").read_text(encoding="utf-8")
    for name in ("import socket", "import requests", "import urllib", "http.client", "subprocess"):
        assert name not in source
