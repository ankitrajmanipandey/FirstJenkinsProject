import argparse
import time

def main():
    parser = argparse.ArgumentParser(description="Simple test script for Jenkins parameters")
    parser.add_argument("--name", default="Ankit", help="Name to greet")
    parser.add_argument("--repeat", type=int, default=1, help="How many times to print greeting")
    parser.add_argument("--sleep", type=float, default=0.5, help="Seconds to sleep between prints")
    args = parser.parse_args()

    for i in range(args.repeat):
        print(f"[{i+1}/{args.repeat}] Hello, {args.name}! (from Jenkins)")
        time.sleep(args.sleep)

    print("Script finished successfully.")

if __name__ == "__main__":
    main()
