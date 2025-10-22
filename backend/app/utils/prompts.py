# backend/app/utils/prompts.py

from typing import List, Dict

def build_prompt(
        question: str, 
        context_chunks: List[Dict],
        source_index: Dict[str, int]) -> str:
    """"
    Builds a detailed prompt for the LLM, including the user's question and
    the retrieved context chunks.
    """
    # Render catalog in numeric order
    catalog = "\n".join([f"{i}. {fn}" for fn, i in sorted(source_index.items(), key=lambda x: x[1])])

    # Tag each chunk with its numeric source id
    context = "\n\n".join([
        f"Source [{source_index[chunk['filename']]}] ({chunk['filename']}):\n{chunk['content']}"
        for chunk in context_chunks
        if chunk.get('content')
    ])

    # The prompt template instructs the LLM on how to behave
    prompt = f"""
    You are a helpful AI assistant. Answer the user's question based ONLY on the
    context provided below. If the context does not contain the answer, state
    that you don't have enough information to answer.
    Do not use any external knowledge or your own prior training.
    Your response should be direct, concise, and not include any conversational phrases, explanations, or
    apologies. Do not mention that you are answering based on the provided context.
    Citations: After each claim, add a numeric inline marker like [1], [2].
    Strictly DO NOT write any section titled "Sources:" or list filenames in your answer.

    Available source (for references)
    {catalog}

    Context:
    {context}

    Please provide a detailed answer to the user's question based on the provided context.
    When you use information from a source, cite it immediately after the information as a superscript-like [n].

    Question:
    {question}

    Answer:
    """.strip()

    return prompt