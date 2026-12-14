import csv

# Save papers to CSV
def save_papers_to_csv(papers, filename):

    try:
        with open(filename, "w", encoding="utf-8-sig", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                "Title",
                "Authors",
                "Year",
                "Citations",
                "DOI",
                "Source"
            ])

            for paper in papers:
                writer.writerow([
                    paper.title,
                    ", ".join(paper.authors or []),
                    paper.publication_year,
                    paper.citation_count,
                    paper.doi,
                    paper.source
                ])

        print(f"\nPapers successfully saved to {filename}")

    except OSError as error:
        print(f"Error saving papers: {error}")

# Save similar papers to CSV
def save_similar_papers_to_csv(similar_papers, filename):
    try:
        with open(filename, "w", encoding="utf-8-sig", newline="") as file:
            writer = csv.writer(file)

            writer.writerow([
                "Title",
                "Authors",
                "Year",
                "Citations",
                "DOI",
                "Source",
                "Article URL",
                "Similarity Score"
            ])

            for paper, score in similar_papers:
                writer.writerow([
                    paper.title,
                    ", ".join(paper.authors or []),
                    paper.publication_year,
                    paper.citation_count,
                    paper.doi,
                    paper.source,
                    paper.article_url,
                    round(float(score), 4)
                ])

        print(f"\nSimilar papers successfully saved to {filename}")

    except OSError as error:
        print(f"Error saving similar papers: {error}")
