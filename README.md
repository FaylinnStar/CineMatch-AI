# 🎬 CineMatch-AI
### Hybrid Movie Recommendation System

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Hybrid%20Filtering-green)
![Status](https://img.shields.io/badge/Status-Functional-brightgreen)

CineMatch-AI is a hybrid movie recommendation system that combines content-based and collaborative filtering to recommend similar movies. It features an interactive Streamlit interface and integrates the TMDB API to display movie posters.

## 📌 Project Objective

Traditional recommendation systems often rely on a single approach. CineMatch-AI combines movie metadata and user rating patterns to generate more relevant recommendations.

## ✨ Features

- Hybrid movie recommendation engine
- Content-based filtering using TF-IDF and cosine similarity
- Collaborative filtering using movie ratings
- Interactive movie selection
- Movie posters through the TMDB API
- Streamlit web interface
- Saved machine learning artifacts for faster inference

## 🛠️ Technology Stack


| Technology | Purpose |
|---|---|
| Python | Core programming |
| Pandas | Data manipulation |
| NumPy | Numerical computation |
| Scikit-learn | Machine learning and similarity analysis |
| Streamlit | Interactive web application |
| Joblib | Model serialization and loading |
| TMDB API | Movie poster integration |
| Jupyter Notebook | Exploratory data analysis |

## 🧠 Recommendation Methodology

## Application Preview

![CineMatch-AI showing movie recommendations with posters](assets/screenshots/recommendations.png)

## 🚀 Live Demo

[Launch CineMatch-AI](https://faylinnstar-cinematch-ai-srcapp-t0fxxs.streamlit.app)

### Content-Based Filtering
Movie metadata is transformed into numerical feature vectors using TF-IDF. Cosine similarity is used to identify movies with similar characteristics.

### Collaborative Filtering
User–movie rating patterns are used to identify relationships between movies based on audience preferences.

### Hybrid Filtering
Content-based and collaborative similarity scores are combined to rank movie recommendations.

## 🔄 System Workflow

```mermaid
flowchart TD
    A[MovieLens and TMDB Datasets] --> B[Data Cleaning and EDA]
    B --> C[Content-Based Filtering]
    B --> D[Collaborative Filtering]
    C --> E[Hybrid Recommendation Engine]
    D --> E
    E --> F[Ranked Movie Recommendations]
    F --> G[Streamlit Interface]
    H[TMDB API] --> G
```

## 📂 Project Structure

```text
CineMatch-AI/
├── data/
│   ├── movielens/
│   ├── tmdb_5000_movies.csv
│   └── tmdb_5000_credits.csv
├── models/
│   ├── cinematch_artifacts.pkl
│   ├── content_based_artifacts.pkl
│   ├── hybrid_movie_mapping.pkl
│   └── hybrid_movie_metadata.pkl
├── notebooks/
│   └── 01_EDA.ipynb
├── src/
│   └── app.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 🚀 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/FaylinnStar/CineMatch-AI.git
cd CineMatch-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the TMDB API

Create a `.env` file in the project root using `.env.example` as a reference.

```env
TMDB_API_KEY=your_tmdb_api_key_here
```

Replace the placeholder with your own TMDB API key.

### 5. Run the application

```bash
streamlit run src/app.py
```

## 📊 Datasets

- [MovieLens](https://grouplens.org/datasets/movielens/) — Movie ratings and metadata.
- [TMDB 5000 Movie Dataset](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata) — Movie metadata for analysis and content-based recommendations.

## 🔮 Future Improvements

- Personalized user profiles
- Recommendation evaluation metrics
- Genre-based filtering
- Cloud deployment
- Improved recommendation ranking

## 👩‍💻 Author

**Shreya Karmakar**

B.Tech in Computer Science & Design

Data Analytics | Artificial Intelligence | Machine Learning

---

⭐ If you find this project interesting, consider giving it a star.