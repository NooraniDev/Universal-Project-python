def is_valid_name(text):
    """Return True if the name has only letters and spaces."""
    return text != "" and text.replace(" ", "").isalpha()


def read_score(prompt):
    """Ask until the user types a whole number from 0 to 20."""
    while True:
        text = input(prompt).strip()
        if text.isdecimal() and int(text) >= 0 and int(text) <= 20:
            return int(text)
        print("Please enter a whole number between 0 and 20.")


def grade(average):
    """Return the letter grade for an average."""
    if average >= 17:
        return "A"
    elif average >= 14:
        return "B"
    elif average >= 10:
        return "C"
    else:
        return "F"


def print_report(report):
    """Print the report table."""
    print()
    print(" REPORT CARD ".center(40, "="))
    print(f"{'Name':<18}{'Average':>10}{'Grade':>8}")
    print(report, end="")
    print("-" * 40)


def main():
    report = ""
    student_count = 0
    total_scores = 0
    passed_count = 0
    count_a = 0
    count_b = 0
    count_c = 0
    count_f = 0
    best_name = ""
    best_avg = -1

    print(" Class Report Card ".center(40, "="))

    while True:
        print()
        name = input("Student name: ").strip()

        if name.lower() == "end":
            break

        if not is_valid_name(name):
            print("Use letters and spaces only.")
        else:
            name = name.title()
            s1 = read_score("Score 1 (0-20): ")
            s2 = read_score("Score 2 (0-20): ")
            s3 = read_score("Score 3 (0-20): ")

            avg = round((s1 + s2 + s3) / 3, 2)
            letter = grade(avg)
            print(f"{name}: {avg:.2f} ({letter})")

            student_count += 1
            total_scores += s1 + s2 + s3
            if avg >= 10:
                passed_count += 1

            if letter == "A":
                count_a += 1
            elif letter == "B":
                count_b += 1
            elif letter == "C":
                count_c += 1
            else:
                count_f += 1

            if avg > best_avg:
                best_avg = avg
                best_name = name

            report += f"{name[:16]:<18}{avg:>10.2f}{letter:>8}\n"

    if student_count == 0:
        print("No students were recorded.")
    else:
        class_avg = round(total_scores / (student_count * 3), 2)
        print_report(report)
        print(f"{'Students':<16}: {student_count}")
        print(f"{'Class average':<16}: {class_avg:.2f}")
        print(f"{'Best student':<16}: {best_name} ({best_avg:.2f})")
        print(f"{'Passed':<16}: {passed_count}")
        print(f"{'A/B/C/F':<16}: {count_a}/{count_b}/{count_c}/{count_f}")


main()
