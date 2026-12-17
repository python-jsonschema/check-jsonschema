from __future__ import annotations

import pathlib

import pytest

from check_jsonschema.identify_filetype import path_to_type


@pytest.mark.parametrize(
    ("path", "expected"),
    [
        ("config.json", "json"),
        ("config.JSON", "json"),
        ("config.yaml", "yaml"),
        ("config.YAML", "yaml"),
        ("config.Yml", "yaml"),
        ("config.toml", "toml"),
        ("config.TOML", "toml"),
        ("config.json5", "json5"),
        ("config.Json5", "json5"),
        ("config.geojson", "json"),
        (pathlib.Path("config.YAML"), "yaml"),
        (pathlib.Path("config.JSON"), "json"),
    ],
)
def test_extension_is_matched_case_insensitively(path, expected):
    assert path_to_type(path) == expected


@pytest.mark.parametrize("path", ["config", "config.unknown", pathlib.Path("config")])
def test_an_unknown_extension_falls_back_to_the_default(path):
    assert path_to_type(path) == "json"
    assert path_to_type(path, default_type="yaml") == "yaml"
