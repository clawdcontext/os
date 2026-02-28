"""Unit tests for the AI inference engine."""

import pytest

from src.ai.inference import InferenceEngine


def test_engine_init():
    engine = InferenceEngine(model_name="test-model")
    assert engine.model_name == "test-model"
    assert not engine.is_loaded


def test_engine_load():
    engine = InferenceEngine()
    engine.load()
    assert engine.is_loaded


def test_predict_requires_load():
    engine = InferenceEngine()
    with pytest.raises(RuntimeError, match="Model not loaded"):
        engine.predict("hello")


def test_predict_empty_prompt():
    engine = InferenceEngine()
    engine.load()
    with pytest.raises(ValueError, match="non-empty string"):
        engine.predict("")


def test_predict_returns_dict():
    engine = InferenceEngine(model_name="my-model")
    engine.load()
    result = engine.predict("What is the CPU temperature?")
    assert isinstance(result, dict)
    assert result["model"] == "my-model"
    assert "response" in result
