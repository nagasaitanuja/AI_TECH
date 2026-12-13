"""
Task 1: Content Chunker
Chunks article bodies into searchable, semantic text chunks with source metadata.
"""

def chunk_text(text, max_chunk_words=100, overlap_words=20):
    """Splits long articles into overlapping word chunks."""
    words = text.split()
    if not words:
        return []
    
    chunks = []
    start = 0
    while start < len(words):
        end = min(start + max_chunk_words, len(words))
        chunk = " ".join(words[start:end])
        chunks.append(chunk)
        if end == len(words):
            break
        start += (max_chunk_words - overlap_words)
    return chunks

def build_article_chunks(article_dict):
    """Generates chunk objects with full traceability."""
    content = article_dict.get("content", "")
    text_chunks = chunk_text(content)
    
    if not text_chunks:
        text_chunks = [article_dict.get("title", "")]
        
    result = []
    for idx, c in enumerate(text_chunks):
        result.append({
            "chunk_id": f"{article_dict['id']}_c{idx}",
            "article_id": article_dict["id"],
            "title": article_dict["title"],
            "url": article_dict["url"],
            "category": article_dict.get("category", "General"),
            "text": c
        })
    return result
