# test_services.py
import pytest
from services import CourseService # מייבאים את המחלקה שאנו בודקים

# 1. יצירת "בסיס נתונים מזויף" לבדיקה
MOCK_DB_FOR_TESTS = {
    "cs": [
        {"id": "101", "name": "Intro", "prereqs": []},
    ],
    "math": [
        {"id": "901", "name": "Calculus", "prereqs": []},
    ]
}

# 2. שימוש ב-Fixture של PyTest:
# זהו "Setup" שרץ לפני כל פונקציית בדיקה ומכין לה את הסביבה.
@pytest.fixture
def service():
    """יוצר מופע חדש של CourseService עם ה-DB המזויף"""
    # מזריקים את ה-DB המזויף, לא את האמיתי מ-data.py!
    service = CourseService(db=MOCK_DB_FOR_TESTS)
    return service

# 3. כתיבת הבדיקה הראשונה
# שם הפונקציה חייב להתחיל ב-test_
def test_find_courses_by_dept_success(service):
    # ARRANGE (הכנה) - נעשה ע"י ה-fixture

    # ACT (פעולה)
    courses = service.find_courses_by_dept("cs")

    # ASSERT (בדיקה)
    assert courses is not None
    assert len(courses) == 1
    assert courses[0]["name"] == "Intro"

# 4. כתיבת בדיקת "מקרה קצה"
def test_find_courses_by_dept_not_found(service):
    # ARRANGE

    # ACT
    courses = service.find_courses_by_dept("physics")

    # ASSERT
    assert courses is None # מצפים לקבל None

def test_get_formatted_prereqs_empty(service):
    # ARRANGE
    course = MOCK_DB_FOR_TESTS["cs"][0] # הקורס "Intro"

    # ACT
    prereqs_str = service.get_formatted_prereqs(course)

    # ASSERT
    assert prereqs_str == "None"


# --- מעבדה 5: הלוגיקה שה-GUI צריך נכנסת ל-Service, עם בדיקה ---
def test_get_departments_sorted(service):
    assert service.get_departments() == ["cs", "math"]


def test_get_departments_empty_db():
    assert CourseService(db={}).get_departments() == []


# --- STU-501: filter courses by part of the name ---
SEARCH_DB = {
    "cs": [
        {"id": "101", "name": "Intro to CS", "prereqs": []},
        {"id": "202", "name": "Data Structures", "prereqs": ["101"]},
        {"id": "303", "name": "Algorithms", "prereqs": ["202"]},
    ],
    "math": [],
}


@pytest.fixture
def search_service():
    return CourseService(db=SEARCH_DB)


def test_search_courses_case_insensitive(search_service):
    result = search_service.search_courses("cs", "data")
    assert [c["name"] for c in result] == ["Data Structures"]


def test_search_courses_upper_case_query(search_service):
    result = search_service.search_courses("cs", "DATA")
    assert [c["name"] for c in result] == ["Data Structures"]


def test_search_courses_strips_spaces(search_service):
    result = search_service.search_courses("cs", "  algo  ")
    assert [c["name"] for c in result] == ["Algorithms"]


def test_search_courses_empty_query_returns_all(search_service):
    assert search_service.search_courses("cs", "") == SEARCH_DB["cs"]


def test_search_courses_spaces_only_returns_all(search_service):
    assert search_service.search_courses("cs", "   ") == SEARCH_DB["cs"]


def test_search_courses_no_match_returns_empty_list(search_service):
    assert search_service.search_courses("cs", "biology") == []


def test_search_courses_unknown_dept_returns_none(search_service):
    assert search_service.search_courses("physics", "data") is None


def test_search_courses_existing_empty_dept(search_service):
    assert search_service.search_courses("math", "") == []
