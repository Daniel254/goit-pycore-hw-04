'''
Calculate the total salary and average salary of employees listed in a file.
Each line in the file contains an employee's name and their salary, separated by a comma.
Return the total salary and average salary as a tuple.
'''
def total_salary(path):
    total = 0
    count = 0
    try:
        with open(path, 'r') as file:
            for line in file:
                salary = line.strip().split(',')
                total += int(salary)
                count += 1
        if count > 0:
            average = total / count
            return total, round(average)
        else:
            return 0, 0
    except FileNotFoundError:
        print(f"The file at {path} was not found.")
        return None
    # Exception handling for file is corrupted
    except ValueError:
        print("There was an error processing the file. Please ensure it is formatted correctly.")
        return None
    except IOError:
        print("An I/O error occurred while handling the file.")
        return None
    except Exception as e:
        print(f"An error occurred: {e}")
        return None
    
if __name__ == "__main__":
    path = 'employees.txt'
    total, average = total_salary(path)
    print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")