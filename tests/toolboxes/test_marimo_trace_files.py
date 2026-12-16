"""Regression tests for live B-scan file discovery."""

from gprMax.toolboxes.Marimo.trace_files import discover_bases, find_trace_files


def test_digit_ending_prefix_preserves_run_numbers(tmp_path):
    names = ("line2.h5", "line21.h5", "line210.h5", "line22.h5", "line2_merged.h5")
    for name in names:
        (tmp_path / name).touch()

    matches = find_trace_files(str(tmp_path), "line2")

    assert [(number, path.name) for number, path in matches] == [
        (1, "line21.h5"),
        (2, "line22.h5"),
        (10, "line210.h5"),
    ]


def test_trace_discovery_uses_literal_prefix(tmp_path):
    for name in ("line[2]1.h5", "line[2]2.h5", "line21.h5"):
        (tmp_path / name).touch()
    assert [number for number, _ in find_trace_files(str(tmp_path), "line[2]")] == [1, 2]


def test_auto_discovery_keeps_unambiguous_prefixes(tmp_path):
    for name in ("line1.h5", "line2.h5", "other9.h5", "line_merged.h5"):
        (tmp_path / name).touch()
    (tmp_path / "folder1.h5").mkdir()
    assert discover_bases(str(tmp_path)) == {"line": 2, "other": 1}
