import argparse
from multi_linear_search import Token, Sentence, Corpus


def parse_query(query_str):
    """Convert a comma-separated query string (e.g., 'ps=N, tx=hello') to a dictionary."""
    query = {}
    for part in query_str.split(","):
        if "=" in part:
            key, value = part.strip().split("=")
            query[key.strip()] = value.strip()
    return query

def main():
    while True:
        print("\nMenu:")
        print("0. Load corpus")
        print("1. List all sentence IDs")
        print("2. Get sentence by ID")
        print("3. Search for tokens in corpus")
        print("4. Sequence search")
        print("5. Backward context search")
        print("6. Bye")
        choice = input("Enter your choice: ").strip()

        if choice == '0':
            path = input("Enter file path to load from:")
            corpus = Corpus()
            corpus.load_corpus(path)
            print(f"Corpus loaded with {corpus.length} sentences.")


        elif choice == "1":
            print("\nSentence IDs:")
            for sentence in corpus.sentences:
                print(sentence.id)

        elif choice == "2":
            sentence_id = input("Enter sentence ID: ").strip()
            sentence = corpus.get_by_id(sentence_id)
            if sentence:
                sentence.pretty_print()
            else:
                print("Sentence not found.")

        elif choice == "3":
            query_str = input("Enter query (e.g., ps=N, tx=hello): ")
            query = parse_query(query_str)
            results = corpus.search(query)
            if results:
                print(f"\nFound {len(results)} sentence(s) with matching token(s):")
                for sentence in results:
                    sentence.pretty_print()
            else:
                print("No matching tokens found.")

        elif choice == "4":
            layer = input("Enter layer (e.g., ps, tx): ").strip()
            seq_str = input("Enter sequence (comma-separated, e.g., PRT,PRO,CONJ,CONJ): ")
            sequence = [x.strip() for x in seq_str.split(",")]
            results = corpus.sequence_search(layer, sequence)
            if results:
                print("\nSequence search results:")
                for sent, sequences in results:
                    print(f"Sentence ID: {sent.id}")
                    for seq in sequences:
                        print(" -> ".join([token.get(layer) for token in seq]))
            else:
                print("No matching sequences found.")

        elif choice == "5":
            target_str = input("Enter target query (e.g., ps=V): ")
            target_query = parse_query(target_str)
            
            predecessor_str = input("Enter predecessor query (or press Enter to skip): ")
            predecessor_query = parse_query(predecessor_str) if predecessor_str.strip() else None
            
            successor_str = input("Enter successor query (or press Enter to skip): ")
            successor_query = parse_query(successor_str) if successor_str.strip() else None

            results = corpus.backward_context_search(target_query, predecessor_query, successor_query)
            if results:
                print("\nBackward context search results:")
                for sent, matches in results:
                    print(f"Sentence ID: {sent.id}")
                    for match in matches:
                        pred, target, succ = match
                        pred_val = pred.get("tx") if pred else "None"
                        target_val = target.get("tx") if target else "None"
                        succ_val = succ.get("tx") if succ else "None"
                        print(f"Predecessor: {pred_val}, Target: {target_val}, Successor: {succ_val}")
            else:
                print("No matching context found.")

        elif choice.lower() == "6":
            print("Bye")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
