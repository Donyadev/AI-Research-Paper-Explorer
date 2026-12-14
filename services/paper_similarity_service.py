from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Find similar papers
class PaperSimilarityService:

    # Find papers similar( selected paper)
    def find_similar_papers(self,papers, selected_index,top_n=5):

            documents=[

            ]
            for paper in papers:
                text= paper.title

                if paper.abstract:
                    text+= " " + paper.abstract
                documents.append(text)

            # Vectorization
            vectorizer = TfidfVectorizer()
            tfidf_matrix = vectorizer.fit_transform(documents)


            similarity_matrix = cosine_similarity(tfidf_matrix)

            selected_similarities = similarity_matrix[selected_index]

            similar_papers = []

            for index, score in enumerate(selected_similarities):
                if index != selected_index and score >= 0.05:
                    similar_papers.append((papers[index], score))

            similar_papers.sort(key=lambda item: item[1], reverse=True)

            return similar_papers[:top_n]
