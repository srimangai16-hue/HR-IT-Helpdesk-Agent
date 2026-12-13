
import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
KNOWLEDGE_FILE = BASE_DIR / "data" / "knowledge_base.json"


def load_knowledge():
    with open(KNOWLEDGE_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def get_response(user_query):
    knowledge = load_knowledge()
    query = user_query.lower()

    for category, topics in knowledge.items():
        for keyword, answer in topics.items():
            words = keyword.replace("_", " ").split()

            if keyword in query or any(
                word in query for word in words
            ):
                return answer

    return (
        "Sorry, I could not find a suitable answer. "
        "Please contact the HR or IT support team."
    )


def main():
    print("=" * 45)
    print("WELCOME TO HR & IT HELPDESK AGENT")
    print("=" * 45)

    while True:
        question = input("\nYou: ").strip()

        if question.lower() in ["exit", "quit", "bye"]:
            print("Agent: Thank you! Goodbye.")
            break

        if not question:
            print("Agent: Please enter a question.")
            continue

        answer = get_response(question)
        print("Agent:", answer)


if __name__ == "__main__":
    main()
