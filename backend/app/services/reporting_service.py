from app.services.retrieval import (
    retrieve_similar_documents
)

from app.services.llm_service import (
    llm_service
)

async def generate_sitrep(
    db,
    query: str
):

    docs = await retrieve_similar_documents(
        db,
        query
    )

    context = "\n\n".join([
        doc.content
        for doc in docs
    ])

    prompt = f"""

    Using the humanitarian reports below,
    generate an operational situation report.

    Reports:
    {context}

    """

    response = await llm_service.generate(
        prompt
    )

    return response