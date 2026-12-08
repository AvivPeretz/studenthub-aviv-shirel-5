# gui_main.py - step-4: שיפורי UX
# מה השתנה מ-step-3?
#   הוצאנו את ה-sleep (את הפתרון האמיתי לשרת איטי נראה במעבדה 7).
#   כל שינוי במסך כאן נובע מעיקרון UX (הטבלה ב-CHANGES.md):
#   תפריט מחלקות במקום הקלדה, בחירת סטודנט, טבלה, מחיר אישי מודגש, שורת סטטוס.
#   ⚠️ הלוגיקה עדיין בתוך ה-View (Smart UI). את זה מתקנים במעבדה 6 (MVP).
import sys

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QComboBox,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QAbstractItemView,
    QLineEdit,
)

from data import COURSES_DB
from services import CourseService
from student import Student
from main import choose_pricing_strategy   # ⚠️ עדיין תלוי ב-CLI (מעבדה 6)

# "המשתמשים במערכת" (במקום מסך התחברות)
STUDENTS = [
    Student("1", "Dana", "cs"),
    Student("2", "Yossi", "math"),
    Student("3", "Noa", "cs", is_excellent=True),
]

COLUMNS = ["ID", "Course", "Prerequisites", "Price", "Your price"]
COL_PRICE, COL_FINAL = 3, 4


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("StudentHub - Course Search")
        self.resize(760, 380)

        self.service = CourseService(db=COURSES_DB)

        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QVBoxLayout(central)

        title = QLabel("Course Search")
        title.setStyleSheet("font-size: 20px; font-weight: bold;")
        main_layout.addWidget(title)

        # --- שורת הבחירה: מי אני, ואיזו מחלקה ---
        self.student_combo = QComboBox()
        for s in STUDENTS:
            label = f"{s.name} ({s.department}{', excellent' if s.is_excellent else ''})"
            self.student_combo.addItem(label, s)        # הנתון הנלווה (userData) = האובייקט עצמו

        # אין יותר הקלדה חופשית: המשתמש בוחר רק מה שקיים (מניעת שגיאות)
        self.dept_combo = QComboBox()
        self.dept_combo.addItems(self.service.get_departments())

        choose_row = QHBoxLayout()
        choose_row.addWidget(QLabel("Student:"))
        choose_row.addWidget(self.student_combo)
        choose_row.addSpacing(24)
        choose_row.addWidget(QLabel("Department:"))
        choose_row.addWidget(self.dept_combo)
        choose_row.addStretch()                          # דוחף את הבחירות שמאלה
        main_layout.addLayout(choose_row)

        # --- STU-501: סינון חי לפי שם הקורס ---
        self.filter_edit = QLineEdit()
        self.filter_edit.setPlaceholderText("Filter by course name...")   # זיהוי עדיף על היזכרות
        self.filter_edit.setClearButtonEnabled(True)                      # X לניקוי: שליטה וחופש

        filter_row = QHBoxLayout()
        filter_row.addWidget(self.filter_edit)
        main_layout.addLayout(filter_row)

        # --- טבלת תוצאות במקום טקסט רץ ---
        self.table = QTableWidget(0, len(COLUMNS))
        self.table.setHorizontalHeaderLabels(COLUMNS)
        self.table.horizontalHeaderItem(COL_FINAL).setToolTip("Price after your personal discount")
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)        # קריאה בלבד
        self.table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.table.setAlternatingRowColors(True)
        self.table.verticalHeader().setVisible(False)
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)                  # דרישות הקדם מקבלות את המקום הפנוי
        main_layout.addWidget(self.table)

        self.connect_signals()
        self.refresh_results()   # יש תוצאות כבר בפתיחה, בלי "מסך ריק"

    def connect_signals(self):
        # אין כפתור Search: כל שינוי בחירה מעדכן מיד (פחות צעדים)
        # currentIndexChanged משדר גם נתון: את האינדקס החדש
        self.student_combo.currentIndexChanged.connect(self.refresh_results)
        self.dept_combo.currentIndexChanged.connect(self.refresh_results)
        # textChanged: מתעדכן תוך כדי הקלדה, בלי כפתור Search
        self.filter_edit.textChanged.connect(self.refresh_results)

    def refresh_results(self, _index=None):
        # ⚠️ עדיין Smart UI: קלט + החלטה עסקית + חישוב + תצוגה באותה פונקציה
        student = self.student_combo.currentData()
        dept = self.dept_combo.currentText()
        query = self.filter_edit.text()
        # כל ההחלטה "מה מסננים" נמצאת ב-Service (נבדקת ב-PyTest). החלון רק מציג
        courses = self.service.search_courses(dept, query) or []
        strategy = choose_pricing_strategy(student, dept)

        self.table.setRowCount(len(courses))
        for row, course in enumerate(courses):
            final_price = self.service.calculate_price(strategy, course["price"])
            values = [
                course["id"],
                course["name"],
                self.service.get_formatted_prereqs(course),
                f"{course['price']:.2f}",
                f"{final_price:.2f}",
            ]
            for col, value in enumerate(values):
                item = QTableWidgetItem(value)
                if col >= COL_PRICE:   # מספרים מיושרים לימין, כמו בכל טבלה כספית
                    item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
                self.table.setItem(row, col, item)

            if final_price < course["price"]:   # הנחה? מדגישים אותה
                final_item = self.table.item(row, COL_FINAL)
                font = final_item.font()
                font.setBold(True)
                final_item.setFont(font)

        # משוב (Feedback): מה המערכת מציגה עכשיו, ולמי
        if courses:
            noun = "course" if len(courses) == 1 else "courses"
            filter_note = f" matching '{query.strip()}'" if query.strip() else ""
            self.statusBar().showMessage(
                f"{len(courses)} {noun} in '{dept}'{filter_note} - prices for {student.name}"
            )
        elif query.strip():
            self.statusBar().showMessage(f"No course in '{dept}' matches '{query.strip()}'")
        else:
            self.statusBar().showMessage(f"No courses in '{dept}' yet")


def run_app():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    run_app()
