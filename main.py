from conversation import start_conversation

def main():
    situation = input("Enter the situation: ")

    result = start_conversation(situation)

    print(result.verdict)

if __name__ == "__main__":
    main()