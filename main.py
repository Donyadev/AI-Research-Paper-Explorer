from services.PaperService import PaperService
from services.paper_similarity_service import PaperSimilarityService
from utils.helpers import remove_duplicates
from utils.csv_exporter import save_papers_to_csv, save_similar_papers_to_csv

# Get paper limit
def get_max_results():
    while True:
        value = input(
            "How many papers do you want to retrieve? (Default: 50): "
        ).strip()

        # Set paper limit(50)
        if not value:
            return 50

        try:
            max_results = int(value)

            if 1 <= max_results <= 100:
                return max_results

            print("Please enter a number between 1 and 100.")

        except ValueError:
            print("Please enter a valid number.")

# Get number of similar papers
def get_similarity_limit(max_available):
    while True:
        value = input(
            "How many similar papers do you want? (Default: 5): "
        ).strip()

        if not value:
            return min(5, max_available)

        try:
            number = int(value)

            if 1 <= number <= max_available:
                return number

            print(f"Please enter a number between 1 and {max_available}.")

        except ValueError:
            print("Please enter a valid number.")

# Check yes/no input
def ask_yes_no(question):
    while True:
        choice = input(question).strip().lower()

        if choice in ["yes", "y"]:
            return True

        elif choice in ["no", "n"]:
            return False

        else:
            print("Invalid input! Please enter yes/y or no/n.")

# Show papers
def display_papers(papers):
    print(f"\n{'=' * 60}")
    print(f"Found {len(papers)} papers")
    print("=" * 60)

    for index, paper in enumerate(papers, start=1):
        print(f"\nPaper #{index}")
        print(f"Title: {paper.title}")
        print(f"Authors: {', '.join(paper.authors or []) or 'Unknown'}")
        print(f"Year: {paper.publication_year or 'Unknown'}")
        print(f"Citations: {paper.citation_count}")
        print(f"DOI: {paper.doi or 'Not available'}")
        print(f"Source: {paper.source}")
        print(f"Article URL: {paper.article_url or 'Not available'}")
        print("-" * 60)

# Show similar papers
def display_similar_papers(similar_papers):

    print("\n" + "=" * 60)
    print("Similar Papers")
    print("=" * 60)

    if not similar_papers:
        print("No similar papers found.")
        return

    for index, (paper, score) in enumerate(similar_papers, start=1):
        print(f"\n#{index}")
        print(f"Title: {paper.title}")
        print(f"Year: {paper.publication_year or 'Unknown'}")
        print(f"Similarity Score: {score:.2f}")
        print(f"Source: {paper.source}")
        print(f"Article URL: {paper.article_url or 'Not available'}")

# Get user input
max_results = get_max_results()
query = input("Enter your research topic: ").strip()

paper_service = PaperService(max_results=max_results)
similarity_service = PaperSimilarityService()

try:
    # Search papers
    papers = paper_service.search_papers(query)

    # Remove duplicates and limit results
    unique_papers = remove_duplicates(papers)[:max_results]

    if not unique_papers:
        print("\nNo papers found.")

    else:
        # Display results
        display_papers(unique_papers)

        # Save papers
        if ask_yes_no("\nDo you want to save the papers? (yes/no): "):
            save_papers_to_csv(unique_papers, "data/research_papers.csv")
        else:
            print("Papers were not saved.")

        # Find similar papers
        if ask_yes_no("\nDo you want to find similar papers? (yes/no): "):
            if len(unique_papers) > 1:

                # Get paper number
                while True:
                    try:
                        selected_index = int(
                            input(
                                f"Enter paper number (1-{len(unique_papers)}): "
                            )
                        ) - 1

                        if 0 <= selected_index < len(unique_papers):
                            break

                        print("Invalid paper number.")

                    except ValueError:
                        print("Please enter a valid number.")

                # Get number of similar papers
                similarity_limit = get_similarity_limit(len(unique_papers) - 1)

                # Find similar papers
                similar_papers = similarity_service.find_similar_papers(
                    unique_papers,
                    selected_index,
                    top_n=similarity_limit
                )

                display_similar_papers(similar_papers)

                # Save similar papers
                if similar_papers:
                    if ask_yes_no("\nDo you want to save similar papers? (yes/no): "):
                        save_similar_papers_to_csv(
                            similar_papers,
                            "data/similar_papers.csv"
                        )
                    else:
                        print("Similar papers were not saved.")

    print("\nProcess completed.")

# Close API clients
finally:
    paper_service.close()
