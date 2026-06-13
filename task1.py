def load_data(path: str):
    try:
        with open(path, 'r') as file:
            return [el.strip() for el in file.readlines()]
    except FileNotFoundError:
        print("File not found")
        return []

def total_salary(path: str):
    raw_data = load_data(path)

    salaries = []
    for person in raw_data:
        name, salary = person.split(',')
        salaries.append(int(salary.strip()))

    total = sum(salaries)
    average = int(total / len(salaries))

    return(total, average)
    
total, average = total_salary("task1_file")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")