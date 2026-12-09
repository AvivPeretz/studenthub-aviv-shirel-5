# exporters.py
from abc import ABC, abstractmethod

class BaseReportExporter(ABC):

    # 1. זהו ה-Template Method!
    def export(self, courses):
        report = ""
        # שלב 1: מוגדר כאן
        report += self._generate_header()

        # שלב 2: מוגדר כאן, עם קריאה לשלב אבסטרקטי
        for course in courses:
            report += self._format_course_line(course)

        # שלב 3: מוגדר כאן
        report += self._generate_footer()
        return report

    # 2. אלו הצעדים ה"חופשיים" שמשתנים
    @abstractmethod
    def _generate_header(self):
        pass

    @abstractmethod
    def _format_course_line(self, course):
        pass

    @abstractmethod
    def _generate_footer(self):
        pass

# 3. מימוש המחלקות שיודעות "לצבוע" את השלד
class HtmlExporter(BaseReportExporter):
    def _generate_header(self):
        return "<html><body><table>\n"

    def _format_course_line(self, course):
        return f"  <tr><td>{course['id']}</td><td>{course['name']}</td></tr>\n"

    def _generate_footer(self):
        return "</table></body></html>\n"

class CsvExporter(BaseReportExporter):
    def _generate_header(self):
        return "ID,Name\n"

    def _format_course_line(self, course):
        return f"{course['id']},{course['name']}\n"

    def _generate_footer(self):
        return "\n--- End of Report ---"

# --- STU-502: pick the exporter by file extension (a small factory) ---
# The exporters above (Template Method) are not changed.
import os

_EXPORTERS_BY_EXT = {
    ".html": HtmlExporter,
    ".htm": HtmlExporter,
    ".csv": CsvExporter,
}


def exporter_for_path(path):
    """Return the exporter for the file extension (case insensitive).
    Any other extension raises ValueError with a message the user can read."""
    ext = os.path.splitext(path)[1].lower()
    exporter_cls = _EXPORTERS_BY_EXT.get(ext)
    if exporter_cls is None:
        shown = ext if ext else "(no extension)"
        raise ValueError(
            f"Unsupported file type {shown}. Please save as .html, .htm or .csv"
        )
    return exporter_cls()
