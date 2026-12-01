from sqlalchemy import text
from database import engine


def save_movie(
    tmdb_id,
    title,
    release_date,
    rating,
    overview
):

    with engine.connect() as connection:
        
        check_query = text("""
            SELECT tmdb_id
            FROM movie
            WHERE tmdb_id = :tmdb_id
        """)

        existing = connection.execute(
            check_query,
            {
                "tmdb_id": tmdb_id
            }
        ).fetchone()

        if existing:
            return
        
        query = text("""
            INSERT INTO movie
            (
                tmdb_id,
                title,
                release_date,
                rating,
                overview
            )

            VALUES
            (
                :tmdb_id,
                :title,
                :release_date,
                :rating,
                :overview
            )
        """)

        connection.execute(
            query,
            {
                "tmdb_id": tmdb_id,
                "title": title,
                "release_date": release_date,
                "rating": rating,
                "overview": overview
            }
        )

        connection.commit()