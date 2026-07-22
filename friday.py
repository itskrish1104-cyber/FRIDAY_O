"""
###############################################################################
#
# FRIDAY Terminal
#
###############################################################################
"""

from core.brain.assistant import Assistant


def main():

    assistant = Assistant()

    print("=" * 60)
    print("               FRIDAY Operating Assistant")
    print("=" * 60)
    print()
    print("Type 'exit' to quit.")
    print()

    while True:

        command = input("FRIDAY > ").strip()

        if not command:
            continue

        if command.lower() in ("exit", "quit"):

            print("Goodbye!")

            break

        response = assistant.process(command)

        print(response)
        print()


if __name__ == "__main__":
    main()