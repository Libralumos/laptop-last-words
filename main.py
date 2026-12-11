import os

LINE = "Tell my tabs I loved them. And delete my browser history."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()





