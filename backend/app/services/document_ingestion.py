from sqlalchemy.ext.asyncio import AsyncSession

from app.models.document import (
    HumanitarianDocument
)

from app.services.embedding import (
    generate_embedding
)

async def ingest_document(
    db: AsyncSession,
    title: str,
    content: str
):

    embedding = generate_embedding(content)

    doc = HumanitarianDocument(
        title=title,
        content=content,
        embedding=embedding
    )

    db.add(doc)

    await db.commit()

    return doc