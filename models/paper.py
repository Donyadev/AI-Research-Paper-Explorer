from datetime import datetime
from utils.helpers import str_check, number_check

#Paper info
class Paper:
    current_year = datetime.now().year

    # Set paper details
    def __init__(self,title,abstract,authors,citation_count,publication_year,doi= None, source = None, article_url=None):

        self.title= title
        self.abstract= abstract
        self.authors=authors
        self.citation_count = citation_count
        self.publication_year= publication_year
        self.doi=doi
        self.source = source
        self.article_url = article_url
        self.validate_paper()

    # Check authors
    @staticmethod
    def authors_check(authors):
        if not isinstance(authors, list) or not authors:
            return False

        for author in authors:
            if not str_check(author):
                return False

        return True

    # Check paper information
    def validate_paper(self):
        if not str_check(self.title):
            raise ValueError("Title must be a non-empty string.")

        if self.abstract is not None and not str_check(self.abstract):
            raise ValueError("Abstract must be a string.")

        if not number_check(self.citation_count) or self.citation_count < 0:
            raise ValueError("Citation count must be a non-negative integer.")

        if self.authors and not self.authors_check(self.authors):
            raise ValueError("Authors must be a list containing non-empty strings.")

        if self.publication_year is not None:
            if (not number_check(self.publication_year)
                    or self.publication_year < 1
                    or self.publication_year > self.current_year):
                raise ValueError("Invalid publication year.")

        if self.doi is not None and not str_check(self.doi):
            raise ValueError("DOI must be a non-empty string or None.")

    # Get paper summary
    def get_summary(self):
            return (
                f"Title: {self.title}\n"
                f"Abstract: {self.abstract}\n"
                f"Authors: {', '.join(self.authors or [])}\n"
                f"Publication Year: {self.publication_year}\n"
                f"Citations: {self.citation_count}\n"
                f"DOI: {self.doi}"
            )

    # Get paper authors
    def get_authors(self):
        return f"Authors: {', '.join(self.authors)}"

    # Check if paper is recent
    def is_recent(self):
        return (
                self.publication_year is not None
                and self.publication_year >= self.current_year - 5
        )