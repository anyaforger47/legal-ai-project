import json
import os
from main import main

def run_test(test_file):
    print("\n==============================")
    print(f"Running test: {test_file}")
    print("==============================")

    with open(test_file, "r") as f:
        case_data = json.load(f)

    # Overwrite schema.json temporarily
    with open("data/schema.json", "w") as f:
        json.dump(case_data, f, indent=2)

    main()

if __name__ == "__main__":
    test_dir = "tests"

    for file in sorted(os.listdir(test_dir)):
        if file.endswith(".json"):
            run_test(os.path.join(test_dir, file))
