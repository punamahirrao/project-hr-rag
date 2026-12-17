"""Main entry point for the HR assistant application."""

import sys

from hr_assistant.pipeline import build_hr_assistant, ask_hr_assistant

def main():
    #sys.stdout.reconfigure(encoding="utf-8")
    print("Building the HR assistant...")
    agent = build_hr_assistant()
    print("HR assistant is ready.")

    demo_question = ["What is the company's leave policy?",
                     "What is the company's work from home policy?",
                     "What is the company's remote work policy?"
                     ]
    for question in demo_question:
        answer = ask_hr_assistant(agent, question)
        print(f"Q: {question}")
        print("=" * 70)
        print(f"A: {answer}\n  ")
        print("-" * 70)
if __name__ == "__main__":
    main()