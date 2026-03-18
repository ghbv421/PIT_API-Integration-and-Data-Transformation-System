import requests

# Get your key from TheMovieDB.org
TMDB_API_KEY = "80433370a9e707860a2f3fe33bcb4bfc"
BASE_URL = "https://api.themoviedb.org/3"

def get_actor_movie_data(actor_name):
    # 1. API Call: Search for Actor ID
    search_url = f"{BASE_URL}/search/person?api_key={TMDB_API_KEY}&query={actor_name}"
    try:
        search_res = requests.get(search_url, timeout=5)
        search_res.raise_for_status()
        search_data = search_res.json().get('results', [])
    except:
        return None, "External Service Error"

    if not search_data:
        return None, "Actor not found"

    actor_id = search_data[0]['id']
    full_name = search_data[0]['name']

    # 2. API Call: Get Movie Credits
    credits_url = f"{BASE_URL}/person/{actor_id}/movie_credits?api_key={TMDB_API_KEY}"
    credits_res = requests.get(credits_url)
    cast = credits_res.json().get('cast', [])

    # 3. Data Transformation & Computation
    valid_movies = [m for m in cast if m.get('release_date')]
    if not valid_movies:
        return None, "No movie history found"

    # Compute Longevity
    years = [int(m['release_date'][:4]) for m in valid_movies]
    longevity = max(years) - min(years)

    # Clean & Sort: Top 3 movies by rating
    top_movies = sorted(valid_movies, key=lambda x: x.get('vote_average', 0), reverse=True)[:3]

    return {
        "actor_name": full_name,
        "career_longevity_years": f"{longevity} years",
        "total_movies": len(cast),
        "top_performances": [
            {"title": m['title'], "rating": m['vote_average'], "year": m['release_date'][:4]} 
            for m in top_movies
        ]
    }, None