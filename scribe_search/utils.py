from importlib import import_module
from typing import Iterable, Literal

from scribe_search.data import Result, Sub
from scribe_search.search import build_faiss_index, make_sentence_chunks, semantic_search


def load_source(source_type: Literal["srt", "youtube", "video"], source: list[str]) -> Iterable[Sub]:
    Loader = getattr(import_module(f"scribe_search.loaders.{source_type}"), "Loader")
    return Loader.load(source)


def scribe_search(
    source_type: Literal["srt", "youtube", "video"], source: list[str], query: str, top: int = 5
) -> Iterable[Result]:

    subs = load_source(source_type, source)

    chunks = make_sentence_chunks(subs)
    index, _embeddings, texts = build_faiss_index(chunks)

    return semantic_search(query, index, texts, chunks, top)
