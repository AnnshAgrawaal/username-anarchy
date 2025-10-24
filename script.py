import sys
import argparse
from pathlib import Path

def parse_args():
    parser = argparse.ArgumentParser(description="Username Anarchy Tool")
    
    # First Name and Last Name
    parser.add_argument('first',nargs='?', help='First Name')
    parser.add_argument('last',nargs='?', help='Last Name')
    
    # Input File
    parser.add_argument('-i','--input',type=Path, help='Input File')

    # Format Option
    parser.add_argument(
    '--format',
    type=str,
    choices=["first.last", "first_last", "last.first", "a.key", "flast", "firstlast"],
    help='Username format: first.last, first_last, last.first, a.key, flast, firstlast. Default generates multiple.')

    # Output File
    parser.add_argument('-o','--output',type=Path, default=Path('users.txt'),  help='Output File (default: users.txt)')

    return parser.parse_args()

def handle_line(first, second, fmt=None):
    first = first.strip()
    second = second.strip()

    if fmt == "first.last":
        return [f"{first.lower()}.{second.lower()}"]
    elif fmt == "first_last":
        return [f"{first.lower()}_{second.lower()}"]
    elif fmt == "last.first":
        return [f"{second.lower()}.{first.lower()}"]
    elif fmt == "a.key":
        return [f"{first[0].lower()}.{second.lower()}"]
    elif fmt == "flast":
        return [f"{first[0].lower()}{second.lower()}"]
    elif fmt == "firstlast":
        return [f"{first.lower()}{second.lower()}"]
    elif fmt in ("", None):
        # Return all 3 default formats
        return [
            f"{first.lower()}{second.lower()}",        # firstlast
            f"{first.lower()}.{second.lower()}",       # first.last
            f"{first[0].lower()}{second.lower()}",     # flast
        ]
    else:
        print(f"[!] Unknown format: {fmt}", file=sys.stderr)
        sys.exit(1)

def write_output(output_path, results):
    try:
        with open(output_path, "w") as f:
            for line in results:
                f.write(line + "\n")
        print(f"[+] Output written to: {output_path}")
    except Exception as e:
        print(f"[!] Failed to write output: {e}", file=sys.stderr)
        sys.exit(1)

def main():
    args = parse_args()
    results = []

    if args.input:
        if not args.input_file.exists():
            print(f"[!] Error: file '{args.input_file}' not found.", file=sys.stderr)
            sys.exit(1)
        with open(args.input) as f:
            for line in f:
                parts = line.strip().split()
                if len(parts) >= 2:
                    results.extend(handle_line(parts[0], parts[1], args.format))
                else:
                    print(f"[!] Skipping invalid line: {line.strip()}", file=sys.stderr)

    elif args.first and args.last:
        results.extend(handle_line(args.first, args.last, args.format))

    else:
        try:
            line = sys.stdin.readline().strip()
            if not line:
                line = input("Enter two names: ").strip()
            first, second = line.split()[:2]
            results.extend(handle_line(first, second, args.select_format))
        except Exception as e:
            print(f"[!] Invalid input: {e}", file=sys.stderr)
            sys.exit(1)

    # Write results to output file
    write_output(args.output, results)

if __name__ == "__main__":
    main()
