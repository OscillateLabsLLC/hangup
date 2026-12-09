import tomllib
from pathlib import Path

import pytest
from packaging.requirements import Requirement


PYPROJECT = Path(__file__).parent.parent / "pyproject.toml"
# One release from each ovos-workshop line an install must be able to keep:
# Neon Hub, stable ovos-core 2.1 (which caps ovos-workshop below 8), current stable.
SUPPORTED_WORKSHOP_RELEASES = ["0.1.7", "7.0.6", "8.0.0"]


def declared_workshop_requirement() -> Requirement:
    dependencies = tomllib.loads(PYPROJECT.read_text(encoding="utf-8"))["project"]["dependencies"]
    return next(r for r in map(Requirement, dependencies) if r.name == "ovos-workshop")


@pytest.mark.parametrize("release", SUPPORTED_WORKSHOP_RELEASES)
def test_declared_dependency_admits_supported_workshop_line(release):
    assert declared_workshop_requirement().specifier.contains(release)
