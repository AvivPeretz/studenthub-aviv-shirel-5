package com.example.studenthub   // keep the package line Android Studio created for you

import android.os.Bundle
import android.view.View
import android.widget.AdapterView
import android.widget.ArrayAdapter
import android.widget.ListView
import android.widget.Spinner
import android.widget.TextView
import androidx.activity.enableEdgeToEdge
import androidx.appcompat.app.AppCompatActivity
import androidx.core.view.ViewCompat
import androidx.core.view.WindowInsetsCompat

data class Course(val id: String, val name: String, val price: Int)

class MainActivity : AppCompatActivity() {

    // Fixed data, the same as data.py. The real server comes in lab 7.
    private val coursesByDept = mapOf(
        "cs" to listOf(
            Course("101", "Intro to CS", 100),
            Course("202", "Data Structures", 150),
            Course("303", "Algorithms", 200),
        ),
        "math" to listOf(
            Course("901", "Calculus 1", 120),
            Course("902", "Calculus 2", 180),
        ),
    )

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContentView(R.layout.activity_main)

        // Keep the content below the status bar and above the navigation bar
        ViewCompat.setOnApplyWindowInsetsListener(findViewById(R.id.main)) { view, insets ->
            val bars = insets.getInsets(WindowInsetsCompat.Type.systemBars())
            view.setPadding(bars.left, bars.top, bars.right, bars.bottom)
            insets
        }

        val deptSpinner = findViewById<Spinner>(R.id.dept_spinner)
        val courseList = findViewById<ListView>(R.id.course_list)
        val statusText = findViewById<TextView>(R.id.status_text)

        // The user picks from what exists instead of typing (error prevention)
        val departments = coursesByDept.keys.sorted()
        val deptAdapter = ArrayAdapter(this, android.R.layout.simple_spinner_item, departments)
        deptAdapter.setDropDownViewResource(android.R.layout.simple_spinner_dropdown_item)
        deptSpinner.adapter = deptAdapter

        val courseAdapter = ArrayAdapter<String>(this, android.R.layout.simple_list_item_1, mutableListOf())
        courseList.adapter = courseAdapter

        // Like currentIndexChanged in PyQt: the list updates as soon as a department is picked
        deptSpinner.onItemSelectedListener = object : AdapterView.OnItemSelectedListener {
            override fun onItemSelected(parent: AdapterView<*>, view: View?, position: Int, id: Long) {
                val dept = departments[position]
                val courses = coursesByDept[dept].orEmpty()

                courseAdapter.clear()
                courseAdapter.addAll(courses.map { "${it.id}   ${it.name}   ${it.price} NIS" })

                val noun = if (courses.size == 1) "course" else "courses"
                statusText.text = "${courses.size} $noun in '$dept'"
            }

            override fun onNothingSelected(parent: AdapterView<*>) {
                courseAdapter.clear()
                statusText.text = ""
            }
        }
    }
}
