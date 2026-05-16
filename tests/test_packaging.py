import tomllib
from pathlib import Path


def test_pyproject_keeps_test_dependency_out_of_runtime_dependencies():
    data = tomllib.loads(Path("pyproject.toml").read_text(encoding="utf-8"))

    dependencies = data["project"]["dependencies"]
    dev_dependencies = data["project"]["optional-dependencies"]["dev"]

    assert "pytest>=7.4" not in dependencies
    assert "pytest>=7.4" in dev_dependencies


def test_pyproject_keeps_streamlit_in_optional_app_dependencies():
    data = tomllib.loads(Path("pyproject.toml").read_text(encoding="utf-8"))

    dependencies = data["project"]["dependencies"]
    app_dependencies = data["project"]["optional-dependencies"]["app"]

    assert not any(dependency.startswith("streamlit") for dependency in dependencies)
    assert any(dependency.startswith("streamlit") for dependency in app_dependencies)


def test_pyproject_exposes_circuit_tutor_console_script():
    data = tomllib.loads(Path("pyproject.toml").read_text(encoding="utf-8"))

    assert data["project"]["scripts"]["circuit-tutor"] == "circuit_tutor.cli:main"
