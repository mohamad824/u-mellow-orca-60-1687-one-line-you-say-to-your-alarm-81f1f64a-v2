import os

LINE = "I already paid you Tuesday, the floor's ice, and if you keep ringing I'll unplug you and let the cat judge you."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
