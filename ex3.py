import sys
import pathlib
import colorama

''' 
This script prints directory contents
'''
def print_directory_contents(directory):
    colorama.init(autoreset=True)
    path = pathlib.Path(directory)
    
    if not path.is_dir():
        print(colorama.Fore.RED + f"{directory} is not a valid directory.")
        return
        
    def show(item, level=0):
        indent = '\t' * level
        if item.is_dir():
            print(colorama.Fore.BLUE + f"{indent}{item.name}/")
            for child in item.iterdir():
                show(child, level + 1)
        else:
            print(colorama.Fore.GREEN + f"{indent}{item.name}")
            
    show(path)

if __name__ == "__main__":
    print_directory_contents(sys.argv[1])