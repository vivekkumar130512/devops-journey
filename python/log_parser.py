import sys

def count_errors(path):
    count = 0
    with open(path) as f:
        for line in f:
            if "error" in line.lower():
                count += 1
    return count

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 log_parser.py <logfile>")
        sys.exit(1)
    path = sys.argv[1]
    try:
        print(f"{path}: {count_errors(path)} error line(s)")
    except FileNotFoundError:
        print(f"File not found: {path}")
        sys.exit(1)
