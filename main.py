import sys
from analyzer import analyze_logs

def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <log_file>")
        return

    file_path = sys.argv[1]

    errors, warnings, infos, error_lines = analyze_logs(file_path)

    print("\nLog Analysis Summary:")
    print(f"Errors   : {errors}")
    print(f"Warnings : {warnings}")
    print(f"Info     : {infos}")

    print("\nError Details:")
    for err in error_lines:
        print("-", err)

if __name__ == "__main__":
    main()
