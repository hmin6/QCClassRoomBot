"""Smoke test: the package is installed and every layer imports."""

import importlib

import pytest


@pytest.mark.parametrize("layer", ["domain", "scraper", "db", "api"])
def test_layer_imports(layer: str) -> None:
    module = importlib.import_module(f"qcrooms.{layer}")

    assert module.__name__ == f"qcrooms.{layer}"
