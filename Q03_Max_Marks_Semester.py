# ============================================================
# Q3. Maximum Marks per Semester
# Find maximum marks in each semester (valid range: 0–100)
# ============================================================

def max_marks_per_semester():
    num_semesters = int(input("Enter no of semester: "))
    subjects_per_sem = []
    for i in range(1, num_semesters + 1):
        n = int(input(f"Enter no of subjects in {i} semester: "))
        subjects_per_sem.append(n)

    for i in range(1, num_semesters + 1):
        marks = list(map(int, input(f"Marks obtained in semester {i}: ").split()))
        valid = True
        for m in marks:
            if m < 0 or m > 100:
                print("You have entered invalid mark.")
                valid = False
                break
        if valid:
            print(f"Maximum mark in {i} semester: {max(marks)}")

# Uncomment to run interactively:
# max_marks_per_semester()

# --- Static test with sample input ---
def max_marks_static():
    data = {
        1: [50, 60, 70],
        2: [90, 98, 76, 67],
        3: [89, 76],
    }
    for sem, marks in data.items():
        valid = all(0 <= m <= 100 for m in marks)
        if valid:
            print(f"Maximum mark in {sem} semester: {max(marks)}")
        else:
            print("You have entered invalid mark.")

print("Sample Output:")
max_marks_static()
