# AI Research Paper Explorer

A Python application for searching, exploring, and finding similar academic research papers.

This project was developed to practice Python, working with APIs, data processing, and text similarity techniques.

## Features

- Search for academic papers by topic.
- Retrieve papers from OpenAlex and Crossref.
- Display paper details, including title, authors, publication year, citations, DOI, and article URL.
- Remove duplicate papers using DOI and title.
- Find similar papers using TF-IDF and Cosine Similarity.
- Select a paper and find its most similar papers.
- Exclude papers with zero similarity scores.
- Export search results and similar papers to CSV files.
- Validate user input and handle API and file errors.

## Technologies

- Python
- Requests
- Scikit-learn
- TF-IDF
- Cosine Similarity
- CSV
- REST APIs

## APIs

- [OpenAlex](https://openalex.org/)
- [Crossref](https://www.crossref.org/)

## Project Structure

```text
AI-Research-Paper-Explorer/
│
├── api/
│   ├── openalex_client.py
│   ├── crossref_client.py
│   └── semantic_scholar_client.py
│
├── models/
│   └── paper.py
│
├── services/
│   ├── PaperService.py
│   └── paper_similarity_service.py
│
├── utils/
│   ├── helpers.py
│   └── csv_exporter.py
│
├── data/
│   └── .gitkeep
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/Donyadev/AI-Research-Paper-Explorer.git
```

2. Navigate to the project directory:

```bash
cd AI-Research-Paper-Explorer
```

3. Install the required packages:

```bash
pip install -r requirements.txt
```

## Usage

Run the application:

```bash
python main.py
```

Then:

1. Enter the number of papers you want to retrieve.
2. Enter your research topic.
3. Review the retrieved papers.
4. Choose whether to save the results.
5. Choose whether to find similar papers.
6. Select a paper and specify the number of similar papers.
7. Save the similar papers if needed.

## How Similarity Works

The application uses TF-IDF (Term Frequency-Inverse Document Frequency) to convert paper titles and abstracts into numerical vectors.

Cosine Similarity is then used to measure the textual similarity between the selected paper and the other retrieved papers.

The results are sorted by similarity score, from highest to lowest. Papers with zero similarity scores are excluded.

## Output

The application saves CSV files in the `data/` directory:

- `research_papers.csv` – Contains the retrieved research papers.
- `similar_papers.csv` – Contains similar papers and their similarity scores.

These generated CSV files are excluded from GitHub using `.gitignore`.

## Author

**Donya Hamidi**

GitHub: [Donyadev](https://github.com/Donyadev)