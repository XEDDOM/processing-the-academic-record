def process_grades(records: list[str]) -> dict:
    result = {
        "valid_count": 0,
        "average": 0.0,
        "passed": [],
        "skipped": 0,
    }
    for student in records:
        if ":" not in student:
            result["skipped"] += 1
            continue
        name, grade = student.split(": ")
        if name == "" or grade == "" or not grade.isdigit():
            result["skipped"] += 1
            continue
        result["valid_count"] += 1
        result["average"] += int(grade)
        if int(grade) >= 60 and name not in result["passed"]:
            result["passed"].append(name)
    if result["average"] == 0:
        return result
    result["average"] = round(result["average"] / result["valid_count"], 1)
    result["passed"].sort()
    return result

if __name__ == "__main__":
    data = [
        "Иванов: 85",
        "Петров: 42",
        "Сидоров: abc", # битая
        "Козлов: 90",
        ": 55", # битая
        "Иванов: 70", # повтор (считаем как отдельную запись)
    ]
    print(process_grades(data))  # {"valid_count": 4, "average": 71.8, "passed": ["Иванов", "Козлов"], "skipped": 2}
