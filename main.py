import os
LINE = "Seven days unopened by the door and I'm still marinating in your damp swimsuit — open me before the souvenirs declare independence."
def main():
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(out, 0o644)
    print(LINE)
if __name__ == "__main__":
    main()
