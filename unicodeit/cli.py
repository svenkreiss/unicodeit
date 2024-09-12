import sys

from .replace import replace


def main():
    result = [replace(f) for f in sys.argv[1:]]
    print(' '.join(result))

if __name__ == "__main__":
    main()
