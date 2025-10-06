import sys
import config # pyright: ignore[reportMissingImports]
from stats import get_bookbot_report


def main():
    print(sys.argv)
    if len(sys.argv) < 2:
        return sys,exit('Usage: python3 main.py <path_to_book>)')
    else:
        file_path = sys.argv[1]
    config.file_path = file_path
    get_bookbot_report()


main()