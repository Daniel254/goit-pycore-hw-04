'''
Reads cats info from given file.
Returns list of dictionaries with cats info from given file.
'''
def get_cats_info(path):
    cats = []
    try:
        with open(path, 'r') as file:
            for line in file:
                id, name, age = line.strip().split(',')
                cats.append({'id': id, 'name': name, 'age': int(age)})
        return cats
    except FileNotFoundError:
        print(f"The file at {path} was not found.")
        return None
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
    path = 'cats.txt'
    cats_info = get_cats_info(path)
    print(cats_info)