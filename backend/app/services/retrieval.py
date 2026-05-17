from sqlalchemy import text

from app.services.embedding import (
    generate_embedding
)

async def retrieve_similar_documents(
    db,
    query: str,
    limit: int = 5
):

    embedding = generate_embedding(query)

    sql = text("""

    SELECT
        id,
        title,
        content,
        embedding <=> :embedding
            AS distance

    FROM documents

    ORDER BY distance

    LIMIT :limit

    """)

    result = await db.execute(
        sql,
        {
            "embedding": embedding,
            "limit": limit
        }
    )

    return result.fetchall()