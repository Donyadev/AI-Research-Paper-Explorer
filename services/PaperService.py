import re

from api.openalex_client import OpenAlexClient
from api.crossref_client import CrossrefClient
from models.paper import Paper

#Paper search
class PaperService:
    def __init__(self,max_results=50):
        self.openalex_client = OpenAlexClient(per_page=max_results)
        self.crossref_client = CrossrefClient(per_page=max_results)

    # Search papers from different sources
    def search_papers(self, search_query):

        openalex_papers = []
        crossref_papers = []

        # Fetch papers from OpenAlex
        try:
            openalex_papers = self.openalex_client.get_papers(search_query)
        except RuntimeError as error:
            print(f"\nOpenAlex is temporarily unavailable: {error}")

        # Fetch papers from Crossref
        try:
            crossref_papers = self.crossref_client.get_papers(search_query)
        except RuntimeError as error:
            print(f"\nCrossref is temporarily unavailable: {error}")

        paper_objects = []

        #  OpenAlex results
        for paper in openalex_papers:
            paper_obj = Paper(
                title=paper.get("title") or "No title",
                abstract=self.get_openalex_abstract(paper),
                authors=self.get_openalex_authors(paper),
                publication_year=paper.get("publication_year"),
                citation_count=self.normalize_citation_count(
                    paper.get("cited_by_count")
                ),
                doi=paper.get("doi"),
                source="OpenAlex",
                article_url=(
                        paper.get("doi")
                        or (paper.get("primary_location") or {}).get("landing_page_url")
                )
            )

            paper_objects.append(paper_obj)

        #  Crossref results
        for paper in crossref_papers:
            publication = paper.get("published") or {}
            date_parts = publication.get("date-parts") or [[None]]
            year = date_parts[0][0]

            if not isinstance(year, int) or not 1 <= year <= Paper.current_year:
                year = None

            paper_obj = Paper(
                title=(paper.get("title") or ["No title"])[0],
                abstract=self.get_crossref_abstract(paper),
                authors=self.get_crossref_authors(paper),
                publication_year=year,
                citation_count=self.normalize_citation_count(
                    paper.get("is-referenced-by-count")
                ),
                doi=paper.get("DOI"),
                source="Crossref",
                article_url=(
                    f"https://doi.org/{paper['DOI']}"
                    if paper.get("DOI")
                    else ((paper.get("link") or [{}])[0].get("URL"))
                )
            )

            paper_objects.append(paper_obj)

        return paper_objects

    # Get authors from OpenAlex
    def get_openalex_authors(self, paper):
        authors = []

        for author in paper.get("authorships") or []:
            author_info = author.get("author")

            if author_info:
                name = author_info.get("display_name")

                if name:
                    authors.append(name)

        return authors

    # Get abstract from OpenAlex
    def get_openalex_abstract(self, paper):
        abstract_index = paper.get("abstract_inverted_index")

        if not abstract_index:
            return None

        words = {}

        for word, positions in abstract_index.items():
            for position in positions:
                words[position] = word

        sorted_words = sorted(words.items())

        abstract = []

        for position, word in sorted_words:
            abstract.append(word)

        return " ".join(abstract)

    # Get abstract from Crossref
    def get_crossref_abstract(self, paper):
        abstract = paper.get("abstract")

        if not abstract:
            return None

        abstract = re.sub(r"<[^>]+>", "", abstract)

        return abstract.strip()

    # Get authors from Crossref
    def get_crossref_authors(self, paper):
        authors = []

        for author in paper.get("author") or []:
            name = " ".join(
                part for part in [
                    author.get("given"),
                    author.get("family")
                ] if part
            )

            if name:
                authors.append(name)

        return authors

    # Check citation count
    def normalize_citation_count(self, value):
        try:
            count = int(value or 0)
            return max(count, 0)
        except (ValueError, TypeError):
            return 0

    # Close API clients
    def close(self):
        self.openalex_client.close()
        self.crossref_client.close()
