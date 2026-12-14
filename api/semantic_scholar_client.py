import requests
from utils.helpers import str_check, number_check

# Semantic Scholar client
class SemanticScholarClient:
    BASE_URL = "https://api.semanticscholar.org/graph/v1/paper/search"
    API_KEY = "YOUR_API_KEY"

    # Set client options
    def __init__(self, timeout=15, per_page=30):
        self.timeout = timeout
        self.per_page = per_page
        self.session = requests.Session()
        self.validate_settings()

    # Check client settings
    def validate_settings(self):

        if not number_check(self.timeout) or self.timeout <= 0:
            raise ValueError("timeout must be a positive integer.")

        if not number_check(self.per_page) or not 1 <= self.per_page <= 100:
            raise ValueError("per_page must be between 1 and 100.")

    # Get papers from Semantic Scholar
    def get_papers(self, search_query):
        if not str_check(search_query):
            raise ValueError("Search query must be a non-empty string.")

        params = {
            "query": search_query.strip(),
            "limit": self.per_page,
             "fields":"title,authors,year,citationCount,abstract,url,externalIds"
        }
        headers = {
            "x-api-key": self.API_KEY
        }
        try:
            response = self.session.get(
                self.BASE_URL,
                params=params,
                headers=headers,
                timeout=self.timeout)

            response.raise_for_status()

        except requests.exceptions.Timeout as error:
            raise RuntimeError("Semantic Scholar API request timed out.") from error

        except requests.exceptions.ConnectionError as error:
            raise RuntimeError("Unable to connect to Semantic Scholar.") from error

        except requests.exceptions.RequestException as error:
            raise RuntimeError(f"Semantic Scholar API request failed: {error}") from error

        try:
            papers_data = response.json()
        except ValueError as error:
            raise RuntimeError("Invalid JSON response from Semantic Scholar.") from error

        if not isinstance(papers_data, dict):
            raise RuntimeError("Unexpected response format from Semantic Scholar.")

        results = papers_data.get("data", [])

        if not isinstance(results, list):
            raise RuntimeError("Unexpected response format from Semantic Scholar.")

        return results

    # Close session
    def close(self):
        self.session.close()