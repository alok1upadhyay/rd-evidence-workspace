from functools import lru_cache

from transformers import AutoTokenizer


MODEL_NAME = "BAAI/bge-small-en-v1.5"

DEFAULT_CHUNK_SIZE = 450
DEFAULT_OVERLAP = 50


@lru_cache(maxsize=1)
def get_tokenizer():
    return AutoTokenizer.from_pretrained(MODEL_NAME)


def chunk_text(
    text: str,
    chunk_size: int = DEFAULT_CHUNK_SIZE,
    overlap: int = DEFAULT_OVERLAP,
) -> list[str]:

    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than zero")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("Overlap must be non-negative and smaller than chunk size")

    if not text.strip():
        return []

    tokenizer = get_tokenizer()

    tokens = tokenizer.encode(
        text,
        add_special_tokens=False,
    )

    chunks = []

    start = 0

    while start < len(tokens):
        end = start + chunk_size

        chunk_tokens = tokens[start:end]

        chunk_text_value = tokenizer.decode(
            chunk_tokens,
            skip_special_tokens=True,
            clean_up_tokenization_spaces=True,
        )

        if chunk_text_value.strip():
            chunks.append(chunk_text_value)

        start += chunk_size - overlap

    return chunks