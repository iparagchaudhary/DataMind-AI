"""
Simple document tools without permission checks for testing
Use these if you're having SSL issues with Permit.io
"""

from langchain_core.runnables import RunnableConfig
from langchain_core.tools import tool
from django.db.models import Q

from documents.models import Document


@tool
def search_query_documents_simple(query: str, limit: int = 5, config: RunnableConfig = {}):
    """
    Search the most recent LIMIT documents with maximum of 25.
    (Simplified version without permission checks)

    arguments:
    query: string or lookup search across title or content of document
    limit: number of results
    """
    if limit > 25:
        limit = 25
    
    default_lookups = {"active": True}
    
    qs = Document.objects.filter(**default_lookups).filter(
        Q(title__icontains=query) | Q(content__icontains=query)
    ).order_by("-created_at")
    
    response_data = []
    for obj in qs[:limit]:
        response_data.append({
            "id": obj.id,
            "title": obj.title,
            "content": obj.content[:200] if obj.content else ""  # First 200 chars
        })
    return response_data


@tool
def list_documents_simple(limit: int = 5, config: RunnableConfig = {}):
    """
    List the most recent LIMIT documents with maximum of 25.
    (Simplified version without permission checks)

    arguments:
    limit: number of results
    """
    if limit > 25:
        limit = 25
    
    qs = Document.objects.filter(active=True).order_by("-created_at")
    
    response_data = []
    for obj in qs[:limit]:
        response_data.append({
            "id": obj.id,
            "title": obj.title,
            "content": obj.content[:200] if obj.content else ""
        })
    return response_data


@tool
def get_document_simple(document_id: int, config: RunnableConfig):
    """
    Get the details of a document
    (Simplified version without permission checks)
    """
    try:
        obj = Document.objects.get(id=document_id, active=True)
    except Document.DoesNotExist:
        return {"error": f"Document with id {document_id} not found or inactive"}
    
    return {
        "id": obj.id,
        "title": obj.title,
        "content": obj.content,
        "created_at": str(obj.created_at),
        "updated_at": str(obj.updated_at),
    }


# Export simple tools
simple_document_tools = [
    search_query_documents_simple,
    list_documents_simple,
    get_document_simple,
]