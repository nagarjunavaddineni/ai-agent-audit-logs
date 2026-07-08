from agent import run_support_agent


print("=" * 60)

print("AI CUSTOMER SUPPORT AGENT")

print("=" * 60)


while True:

    question = input(
        "\nAsk a support question or type exit: "
    )


    if question.lower() == "exit":

        print("Goodbye.")

        break


    answer = run_support_agent(
        question
    )


    print("\nAssistant:")

    print(answer)