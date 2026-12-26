import argparse
from keyword_search import Interface

s = Interface()

def main() -> None:
    parser = argparse.ArgumentParser(description="Keyword Search CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    search_parser = subparsers.add_parser("search", help="Search movies using keywords")
    search_parser.add_argument("query", type=str, help="Search query")

    build_parser = subparsers.add_parser("build", help="build movies index")
    
    tf_parser = subparsers.add_parser("tf", help="Search tf using docid and term")
    tf_parser.add_argument("docid", type=str, help="docid query")
    tf_parser.add_argument("term", type=str, help="term query")

    idf_parser = subparsers.add_parser("idf", help="Search idf using term")
    idf_parser.add_argument("term", type=str, help="term query")

    tfidf_parser = subparsers.add_parser("tfidf", help="generates tfidf using docid and term")
    tfidf_parser.add_argument("docid", type=str, help="docid query")
    tfidf_parser.add_argument("term", type=str, help="term query")

    bm25_idf_parser = subparsers.add_parser("bm25idf", help="Get BM25 IDF score for a given term")
    bm25_idf_parser.add_argument("term", type=str, help="Term to get BM25 IDF score for")

    args = parser.parse_args()

    match args.command:
        case "search":
            # print the search query here
            print(f"Searching for: {args.query}")
            for r in s.search(args.query):
                print(r,)
        case "build":
            s.build_command()
        case "tf":
            print(s.tf_command(args.docid, args.term))
        case "idf":
            idf = s.idf_command(args.term)
            print(f"Inverse document frequency of '{args.term}': {idf:.2f}")
        case "tfidf":
            tf_idf = s.tfidf_command(args.docid, args.term)
            print(f"TF-IDF score of '{args.term}' in document '{args.docid}': {tf_idf:.2f}")
        case "bm25idf":
            bm25_idf = s.bm25idf_command(args.term)
            print(f"BM25 IDF score of '{args.term}': {bm25_idf:.2f}")
        case _:
            parser.print_help()


if __name__ == "__main__":
    main()
