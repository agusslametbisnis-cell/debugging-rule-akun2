import os

ENTRY = "When a bug only reproduces in production, stop reading the code and diff the environments: print the runtime version, env vars and dependency list from the failing machine first."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
