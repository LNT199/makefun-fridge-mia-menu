ENTRY = "I saw you read Mia's DO NOT TOUCH label as a 2 a.m. menu."


if __name__ == "__main__":
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as output:
            output.write(ENTRY + "\n")
    except OSError:
        pass
