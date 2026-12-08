# StudentHub: Course Search (PyQt)

נקודת ההתחלה של **תרגיל 5** (הנדסת פיתוח מערכות, אריאל תשפ"ז).
זה הקוד שבו סיימנו את מעבדה 5: מסך חיפוש קורסים ב-PyQt6, עם בחירת סטודנט ומחלקה, טבלת מחירים ושורת סטטוס.

## הרצה
```bash
uv venv
.venv\Scripts\activate        # Windows  (Linux/Mac: source .venv/bin/activate)
uv pip install -r requirements.txt
python gui_main.py             # המסך הגרפי
python main.py                 # ממשק שורת הפקודה הישן (עדיין עובד)
pytest -q                      # 34 passed
```

## מבנה
| קובץ | אחריות |
|---|---|
| `gui_main.py` | המסך הגרפי (PyQt6): `MainWindow` |
| `services.py` | `CourseService`: קטלוג הקורסים |
| `data.py` | הנתונים (קורסים, מחירים, דרישות קדם) |
| `strategies.py` | אסטרטגיות תמחור (Strategy Pattern) |
| `exporters.py` | ייצוא CSV/HTML (Template Method Pattern) |
| `student.py` | מחלקת `Student` |
| `main.py` | ממשק שורת פקודה, ו-`choose_pricing_strategy` |
| `test_*.py` | בדיקות PyTest |

## הכלל
לוגיקה (סינון, חישוב, בחירה) נכנסת ל-Service או למודול רגיל, **עם בדיקה**. `gui_main.py` רק קורא לה ומציג.

## מה עושים בתרגיל
- **STU-501**: סינון חי לפי שם קורס
- **STU-502**: ייצוא התוצאות לקובץ (HTML/CSV)

הפרטים בקובץ התרגיל.
