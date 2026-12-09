# Android bonus

The course search screen from gui_main.py, rebuilt for Android.

- activity_main.xml: a LinearLayout with a Spinner for departments, a ListView for courses and a status line.
- MainActivity.kt: fills the Spinner, and updates the list and the status line when a department is picked.
- The data is a fixed list in the code, the same as data.py. There is no server yet.

To run: create a new "Empty Views Activity" project in Android Studio (language Kotlin), replace res/layout/activity_main.xml and MainActivity.kt with these files, keep the package line that Android Studio created, and run on an emulator.
