from coverage.numbits import nums_to_numbits

from recov import format_and_display_results


def test_formatting_demo():
    # Minimal mock data for demonstration
    test_results = [
        {
            "test": "test_unique",
            "lines_overlap": 50.00,
            "arcs_overlap": 0.00,
            "is_redundant": False,
            "total_covered_items": 10,
            "source_lines": {"src/recov/foo.py": nums_to_numbits([1, 2])},
            "source_arcs": set(),
        },
        {
            "test": "test_redundant",
            "lines_overlap": 100.00,
            "arcs_overlap": 100.00,
            "is_redundant": True,
            "total_covered_items": 5,
            "source_lines": {"src/recov/foo.py": nums_to_numbits([3])},
            "source_arcs": set(),
        },
    ]
    test_coverage = {
        "test_unique": {
            "lines": {"src/recov/foo.py": nums_to_numbits([1, 2])},
            "arcs": set(),
        },
        "test_redundant": {
            "lines": {"src/recov/foo.py": nums_to_numbits([3])},
            "arcs": set(),
        },
    }
    source_files = {"src/recov/foo.py"}
    format_and_display_results(
        test_results,
        test_coverage,
        source_files,
        with_branches=False,
        verbose=False,
    )


def test_test_ids_with_rich_markup_are_printed_literally(capsys):
    # A parametrized id like "test_x[/a/b]" reads as a rich closing tag and used to raise MarkupError.
    name = "tests/test_x.py::test_x[/hygiene/chunk-twin-merge]"
    path = "src/pkg[/odd]/foo.py"
    test_results = [
        {
            "test": name,
            "lines_overlap": 100.00,
            "arcs_overlap": 0.00,
            "is_redundant": True,
            "total_covered_items": 1,
            "source_lines": {path: nums_to_numbits([1])},
            "source_arcs": set(),
        },
    ]
    test_coverage = {name: {"lines": {path: nums_to_numbits([1])}, "arcs": set()}}

    format_and_display_results(
        test_results, test_coverage, {path}, with_branches=False, verbose=True
    )

    out = capsys.readouterr().out
    assert f"  • {name}\n" in out  # redundant list
    assert f"\n{name}\n" in out  # verbose heading
    assert f"    {path}: 1\n" in out  # verbose source file line
