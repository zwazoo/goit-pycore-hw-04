'''
Return directory structure
'''

import sys
from pathlib import Path
from colorama import Fore, Style
    
def print_directory_structure(selected_path, level=0):
    indent = '    ' * level

    for el in sorted(selected_path.iterdir()):
        if el.is_dir():
            print(f"{indent}{Fore.BLUE}{el.name}/ {Style.RESET_ALL}")
            print_directory_structure(el, level + 1)
        else:
            print(f"{indent}{Fore.GREEN}{el.name} {Style.RESET_ALL}")

def main():
    # check for args
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <directory_path>")
        return
    
    dir_path = Path(sys.argv[1])

    if not dir_path.exists():
        print(f"{Fore.RED}Error: Path does not exist{Style.RESET_ALL}")
        return

    if not dir_path.is_dir():
        print(f"{Fore.RED}Error: The provided path is not a directory.{Style.RESET_ALL}")
        return

    print_directory_structure(dir_path)

if __name__ == "__main__":
    main()    