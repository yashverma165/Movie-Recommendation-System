# Movie-Recommendation-System
# Movie Recommender System

A simple movie recommender web app built with Streamlit.  
It suggests similar movies and displays their posters using The Movie Database (TMDB) API.

## Features

- Select a movie from the dropdown
- Get 5 recommended movies with posters
- Interactive web interface

## Setup

1. **Clone the repository:**
   ```
   git clone <your-repo-url>
   cd "d:\Minor inAI\Data Science\Data science projects\Recommender System"
   ```

2. **Install dependencies:**
   ```
   pip install -r requirements.txt
   ```

3. **Required files:**
   - `app.py` (main app)
   - `movies.pkl` (movie metadata, must include `movie_id` and `title`)
   - `similarity.pkl` (precomputed similarity matrix)

4. **Run the app:**
   ```
   streamlit run app.py
   ```

## API Key

This app uses TMDB API for fetching movie posters.  
Replace the API key in `app.py` with your own from [TMDB](https://www.themoviedb.org/settings/api).

## File Structure

```
├── app.py
├── movies.pkl
├── similarity.pkl
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.7+
- Streamlit
- Pandas
- Numpy
- Requests

## License

MIT License

---

*For questions or issues, open an issue on GitHub.*
