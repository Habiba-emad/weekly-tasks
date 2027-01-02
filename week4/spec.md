# spec — Student Marks Report

## What it reads
marks.csv in the same folder. Header row: name,quiz,midterm,final. Each row is one student. All marks are numbers from 0 to 100.

## What it prints
One line per student, in file order:
<name>: average <average to 1 decimal> - grade <A|B|C|D|F>
Then one final line: Students: <count>

## Grade bands
A: average >= 90
B: 80 <= average < 90
C: 70 <= average < 80
D: 60 <= average < 70
F: average < 60

## Edge cases
1. Empty file (header only, or zero bytes): print "No students found." and exit 0. Do not crash.
2. Missing mark (empty cell or fewer than 4 columns): print "<name>: skipped - missing mark" and continue with the others.
3. Mark above 100 or below 0: print "<name>: skipped - mark out of range" and continue.

## Checks
1. Run on marks.csv: 8 student lines plus the count line, and Mona Hassan shows 91.7 - A.
2. Header-only file: prints "No students found." and exits 0.
3. Row with an empty final cell: that student is skipped, the rest still print.
4. Row with 140 in a column: that student is skipped with the out-of-range line.
5. marks.csv missing: prints "marks.csv not found" and exits 1, no traceback.

## Constraints
Python 3.11, standard library only (csv, sys). No pip installs. Script under 100 lines. Do not change this spec without asking me.