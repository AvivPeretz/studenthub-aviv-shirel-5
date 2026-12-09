# test_exporters.py - STU-502: pick the exporter by file extension
import pytest

from exporters import exporter_for_path, HtmlExporter, CsvExporter


@pytest.mark.parametrize("path", ["out.html", "out.htm", "OUT.HTML", "C:/reports/Courses.Htm"])
def test_exporter_for_path_html(path):
    assert isinstance(exporter_for_path(path), HtmlExporter)


@pytest.mark.parametrize("path", ["out.csv", "OUT.CSV", "my.report.csv"])
def test_exporter_for_path_csv(path):
    assert isinstance(exporter_for_path(path), CsvExporter)


def test_exporter_for_path_unsupported_extension_raises():
    with pytest.raises(ValueError, match=r"\.txt"):
        exporter_for_path("out.txt")


def test_exporter_for_path_no_extension_raises():
    with pytest.raises(ValueError):
        exporter_for_path("courses")


def test_exporter_for_path_extension_only_in_folder_name_raises():
    # ".csv" in a folder name does not make the file a CSV
    with pytest.raises(ValueError):
        exporter_for_path("reports.csv/courses")


def test_exported_html_contains_only_given_courses():
    courses = [{"id": "202", "name": "Data Structures"}]
    report = exporter_for_path("x.html").export(courses)
    assert "Data Structures" in report
    assert "Algorithms" not in report
