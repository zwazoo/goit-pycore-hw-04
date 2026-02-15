'''
Return total and average salary of devs as tuple
'''

def total_salary(path):
    try:
        with open(path, 'r', encoding='utf-8') as file:
            devs = file.readlines()
            if not devs:
                print('File is empty')
                return 0, 0

            salaries = []

            for dev in devs:
                salary = dev.strip().split(',')

                # check if salary is present in the line
                if len(salary) != 2:
                    continue

                salaries.append(int(salary[1]))

            # if all lines are invalid
            if not salaries:
                return 0, 0

            total = sum(salaries)
            average = total / len(salaries)

            return total, average
    except (FileNotFoundError, IOError):
            print('File not found or cannot be read')
            return 0, 0

# total, average = total_salary("path/to/salary_file.txt")    
total, average = total_salary("salary_file.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")
