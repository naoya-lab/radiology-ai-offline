import argparse
from app.core import answer
from app.memory import save

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", required=True)
    parser.add_argument("--save", action="store_true", help="Opt in to local history")
    args = parser.parse_args()
    question = input("質問: ")
    response = answer(question, args.model)
    print(response)
    if args.save:
        save(question, response)

if __name__ == "__main__":
    main()
