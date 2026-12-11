import json
import logging
import time

DATA_FILE = "grades.json"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s level=%(levelname)s %(message)s"
)

logger = logging.getLogger(__name__)


def load_data():
    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        logger.exception("event=load_data_error")
        return {}


def save_data():
    with open(DATA_FILE, "w") as file:
        json.dump(courses, file, indent=4)

    print("Data saved.")


courses = load_data()


def add_course():
    course_name = input("Enter course name: ").strip()

    if not course_name:
        print("Course name cannot be empty.")
        return

    if course_name in courses:
        print("Course already exists.")
        return

    courses[course_name] = {
        "assignments": {}
    }

    print(f"Course '{course_name}' added.")


def remove_course():
    course_name = input("Enter course name to remove: ").strip()

    if course_name not in courses:
        print("Course not found.")
        return 404

    del courses[course_name]
    print(f"Course '{course_name}' removed.")


def add_assignment():
    course_name = input("Enter course name: ").strip()

    if course_name not in courses:
        print("Course not found.")
        return 404

    assignment_name = input("Enter assignment name: ").strip()

    if not assignment_name:
        print("Assignment name cannot be empty.")
        return

    if assignment_name in courses[course_name]["assignments"]:
        print("Assignment already exists.")
        return

    courses[course_name]["assignments"][assignment_name] = None

    print(f"Assignment '{assignment_name}' added.")


def edit_assignment():
    course_name = input("Enter course name: ").strip()

    if course_name not in courses:
        print("Course not found.")
        return 404

    old_name = input("Enter assignment name to edit: ").strip()

    if old_name not in courses[course_name]["assignments"]:
        print("Assignment not found.")
        return 404

    new_name = input("Enter new assignment name: ").strip()

    if not new_name:
        print("Assignment name cannot be empty.")
        return

    if new_name in courses[course_name]["assignments"]:
        print("An assignment with that name already exists.")
        return

    grade = courses[course_name]["assignments"].pop(old_name)
    courses[course_name]["assignments"][new_name] = grade

    print(f"Assignment renamed to '{new_name}'.")


def enter_grade():
    course_name = input("Enter course name: ").strip()

    if course_name not in courses:
        print("Course not found.")
        return

    assignment_name = input("Enter assignment name: ").strip()

    if assignment_name not in courses[course_name]["assignments"]:
        print("Assignment not found.")
        return 404

    try:
        grade = float(input("Enter grade (0-100): "))

        if grade < 0 or grade > 100:
            print("Grade must be between 0 and 100.")
            return

        courses[course_name]["assignments"][assignment_name] = grade

        print(f"Grade of {grade} entered for '{assignment_name}'.")

    except ValueError:
        logger.exception("event=invalid_grade_input")
        print("Please enter a valid number.")
        return 400


def view_courses():
    if not courses:
        print("No courses found.")
        return 404

    for course_name, course_data in courses.items():
        print(f"\nCourse: {course_name}")

        assignments = course_data["assignments"]

        if not assignments:
            print("  No assignments.")
            continue

        for assignment_name, grade in assignments.items():
            if grade is None:
                print(f"  {assignment_name}: Not graded")
            else:
                print(f"  {assignment_name}: {grade}")


def calculate_course_average(assignments):
    graded_assignments = [
        grade for grade in assignments.values()
        if grade is not None
    ]

    if not graded_assignments:
        return 0

    return sum(graded_assignments) / len(graded_assignments)

def main():
    while True:
        print("\n===== GRADE TRACKER =====")
        print("1. Add Course")
        print("2. Remove Course")
        print("3. Add Assignment")
        print("4. Edit Assignment")
        print("5. Enter Grade")
        print("6. View Courses")
        print("7. Save and Exit")
        print("8. Exit Without Saving")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_course()
        elif choice == "2":
            remove_course()
        elif choice == "3":
            add_assignment()
        elif choice == "4":
            edit_assignment()
        elif choice == "5":
            enter_grade()
        elif choice == "6":
            view_courses()
        elif choice == "7":
            save_data()
            print("Goodbye!")
            break
        elif choice == "8":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

def execute_command(method, path, action):
    """Execute a command and log its status and latency."""
    start = time.perf_counter()
    status = 200

    try:
        result = action()
        if isinstance(result, int):
            status = result

    except Exception:
        status = 500
        logger.exception(
            "event=command_error method=%s path=%s",
            method,
            path
        )
        raise

    finally:
        latency = (time.perf_counter() - start) * 1000

        logger.info(
            "event=request method=%s path=%s status=%s latency_ms=%.2f",
            method,
            path,
            status,
            latency
        )

def main():
    logger.info("event=startup application=grade_tracker")

    while True:
        print("\n===== GRADE TRACKER =====")
        print("1. Add Course")
        print("2. Remove Course")
        print("3. Add Assignment")
        print("4. Edit Assignment")
        print("5. Enter Grade")
        print("6. View Courses")
        print("7. Save and Exit")
        print("8. Exit Without Saving")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            execute_command("ADD", "/courses", add_course)
        elif choice == "2":
            execute_command("REMOVE", "/courses", remove_course)
        elif choice == "3":
            execute_command("ADD", "/assignments", add_assignment)
        elif choice == "4":
            execute_command("EDIT", "/assignments", edit_assignment)
        elif choice == "5":
            execute_command("UPDATE", "/grades", enter_grade)
        elif choice == "6":
            execute_command("VIEW", "/courses", view_courses)
        elif choice == "7":
            execute_command("SAVE", "/data", save_data)
            print("Goodbye!")
            break
        elif choice == "8":
            execute_command("EXIT", "/application", lambda: None)
            print("Goodbye!")
            break
        else:
            logger.warning(
                "event=request method=INVALID path=/menu "
                "status=400 latency_ms=0.00"
            )
            print("Invalid choice.")

if __name__ == "__main__":
    main()