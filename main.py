# main.py

from policy_engine import process_input


def main():

    print("LLM Security Gateway")
    print("Type 'exit' to stop\n")

    while True:

        user_input = input("User Input: ")

        if user_input.lower() == "exit":
            break

        result = process_input(user_input)

        print("\nGateway Decision:")
        print(result)
        print()


if __name__ == "__main__":
    main()