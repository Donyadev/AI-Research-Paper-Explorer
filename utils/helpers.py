
# Check string values
def str_check(value):
    if isinstance(value, str) and value.strip():
        return True
    return False

# Check number values
def number_check(number):
    if isinstance(number, int) and not isinstance(number, bool):
        return True
    return False

# Clean DOI format
def normalize_doi(doi):
    if not doi:
        return None

    doi = doi.lower().strip()

    doi = doi.replace("https://doi.org/", "")
    doi = doi.replace("http://doi.org/", "")
    doi = doi.replace("https://dx.doi.org/", "")
    doi = doi.replace("http://dx.doi.org/", "")
    doi = doi.replace("doi:", "")

    return doi.strip()

# Remove duplicate papers
def remove_duplicates(papers):
    unique_papers = []

    seen_dois = set()
    seen_titles = set()

    duplicate_count = 0

    for paper in papers:
        doi = normalize_doi(paper.doi)

        title = paper.title

        if title:
            title = " ".join(title.lower().strip().split())

        if doi and doi in seen_dois:
            duplicate_count += 1
            continue

        if title and title in seen_titles:
            duplicate_count += 1
            continue

        if doi:
            seen_dois.add(doi)

        if title:
            seen_titles.add(title)

        unique_papers.append(paper)

    print(f"\nFound {duplicate_count} duplicate papers.")

    return unique_papers
