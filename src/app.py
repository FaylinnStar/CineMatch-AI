import streamlit as st
import joblib
import pandas as pd
from pathlib import Path
from sklearn.metrics.pairwise import cosine_similarity

# Page configuration
st.set_page_config(
    page_title="CineMatch AI",
    page_icon="🎬",
    layout="wide"
)

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent
MODELS_DIR = BASE_DIR / "models"


# Load saved artifacts
@st.cache_resource
def load_artifacts():
    collab = joblib.load(
        MODELS_DIR / "cinematch_artifacts.pkl"
    )

    content = joblib.load(
        MODELS_DIR / "content_based_artifacts.pkl"
    )

    mapping = joblib.load(
        MODELS_DIR / "hybrid_movie_mapping.pkl"
    )

    return collab, content, mapping


collab, content, mapping = load_artifacts()

# Collaborative filtering artifacts
movie_matrix = collab["movie_matrix"]
sparse_matrix = collab["sparse_matrix"]

# Content-based filtering artifacts
content_movies = content["movies"]
content_matrix = content["tfidf_matrix"]

# Matrix row indexes
content_id_index = pd.Index(content_movies["id"])
collab_id_index = movie_matrix.index


# Hybrid recommendation function
def hybrid_recommend(movie_id, number=10, content_weight=0.5):

    selected = mapping.loc[
        mapping["movieId"] == movie_id
    ].iloc[0]

    # Find the selected movie in both matrices
    content_idx = content_id_index.get_indexer(
        [selected["tmdbId"]]
    )[0]

    collab_idx = collab_id_index.get_indexer(
        [selected["movieId"]]
    )[0]

    # Calculate content similarity
    content_scores = cosine_similarity(
        content_matrix[content_idx],
        content_matrix
    ).flatten()

    # Calculate collaborative similarity
    collab_scores = cosine_similarity(
        sparse_matrix[collab_idx],
        sparse_matrix
    ).flatten()

    results = mapping.copy()

    # Find positions for all mapped movies
    content_positions = content_id_index.get_indexer(
        results["tmdbId"]
    )

    collab_positions = collab_id_index.get_indexer(
        results["movieId"]
    )

    # Exclude any unmapped rows
    valid = (content_positions >= 0) & (collab_positions >= 0)

    results = results.loc[valid].copy()

    results["content_score"] = content_scores[
        content_positions[valid]
    ]

    results["collab_score"] = collab_scores[
        collab_positions[valid]
    ]

    # Combine both similarity scores
    results["hybrid_score"] = (
        content_weight * results["content_score"]
        + (1 - content_weight) * results["collab_score"]
    )

    # Remove the selected movie
    results = results[
        results["movieId"] != movie_id
    ]

    return (
        results.sort_values("hybrid_score", ascending=False)
        .head(number)[[
            "title_tmdb",
            "content_score",
            "collab_score",
            "hybrid_score"
        ]]
        .reset_index(drop=True)
    )


# Streamlit interface
st.title("🎬 CineMatch AI")
st.write(
    "Discover movies using hybrid content-based "
    "and collaborative filtering."
)

# Movie selection
movie_options = mapping.sort_values("title_tmdb")

movie_ids = movie_options["movieId"].tolist()

movie_labels = dict(zip(
    movie_options["movieId"],
    movie_options["title_movielens"]
))

selected_movie_id = st.selectbox(
    "Select a movie",
    options=movie_ids,
    format_func=lambda x: movie_labels[x]
)

# Adjustable recommendation weights
content_weight = st.slider(
    "Content-based weight",
    min_value=0.0,
    max_value=1.0,
    value=0.5,
    step=0.1
)

st.caption(
    f"Content: {content_weight:.0%} | "
    f"Collaborative: {1 - content_weight:.0%}"
)

# Recommendation button
if st.button("Recommend Movies"):

    with st.spinner("Finding similar movies..."):
        recommendations = hybrid_recommend(
            selected_movie_id,
            number=10,
            content_weight=content_weight
        )

    st.subheader("Recommended Movies")

    st.dataframe(
        recommendations,
        use_container_width=True,
        hide_index=True
    )