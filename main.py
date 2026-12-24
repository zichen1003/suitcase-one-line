import os

LINE = "You sat on me to shut me, and a week later I'm still by the door, zipped around your dirty laundry."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
