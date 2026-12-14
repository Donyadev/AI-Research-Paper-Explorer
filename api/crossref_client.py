import requests
from utils.helpers import str_check, number_check

# Crossref API client
class CrossrefClient:
    BASE_URL = "https://api.crossref.org/works"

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

    # Get papers from Crossref
    def get_papers(self,search_query):
        if not str_check(search_query):
            raise ValueError("Search query must be a non-empty string.")

        params = {
            "query": search_query.strip(),
            "rows": self.per_page}

        try:
            response = self.session.get(
                self.BASE_URL,
                params=params,
                timeout=self.timeout )

            response.raise_for_status()

        except requests.exceptions.Timeout as error:
            raise RuntimeError("Crossref API request timed out.") from error

        except requests.exceptions.ConnectionError as error:
            raise RuntimeError("Unable to connect to Crossref.") from error

        except requests.exceptions.RequestException as error:
            raise RuntimeError(f"Crossref API request failed: {error}") from error


        try:
            papers_data = response.json()
        except ValueError as error:
            raise RuntimeError("Invalid JSON response from Crossref.") from error

        if not isinstance(papers_data, dict):
            raise RuntimeError("Unexpected response format from Crossref.")

        message = papers_data.get("message")

        if not isinstance(message, dict):
            raise RuntimeError("Unexpected response format from Crossref.")
        results=message.get("items",[])
        if not isinstance(results, list):
            raise RuntimeError("Unexpected response format from Crossref.")

        return results

    # Close session
    def close(self):
        self.session.close()