
# A function can written more than one valuse at once



def get_stats(numbers: list) -> tuple:
    total = 0
    largest = numbers[0]

    for num in numbers:
        total = total + num
        if num > largest:
            largest = num

    average = total / len(numbers)
    return total, largest, average    # returning 3 values


scores = [72, 88, 45, 91, 63]
total, largest, average = get_stats(scores)

print(f"Total: {total}")
print(f"Largest: {largest}")
print(f"Average: {average}")



# functions inside functions


def is_pass(mark: int) -> bool:
    return mark >= 40              # returns True or False


def get_grade(mark: int) -> str:
    if mark >= 90:
        return "A"
    elif mark >= 75:
        return "B"
    elif mark >= 60:
        return "C"
    elif mark >= 40:
        return "D"
    else:
        return "F"


def print_result(name: str, mark: int) -> None:
    passed = is_pass(mark)         # uses is_pass
    grade = get_grade(mark)        # uses get_grade
    status = "PASS" if passed else "FAIL"
    print(f"{name}: {mark} — Grade {grade} — {status}")


print_result("Arjun", 82)    # Arjun: 82 — Grade B — PASS
print_result("Sara", 35)    # Sara: 35 — Grade F — FAIL




