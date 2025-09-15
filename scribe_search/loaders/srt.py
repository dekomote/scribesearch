import os
from datetime import time
from typing import Iterable

import webvtt
from webvtt.errors import MalformedCaptionError

from scribe_search.data import Sub
from scribe_search.exceptions import InvalidSource
from scribe_search.loaders import LoaderInterface


class Loader(LoaderInterface):

    @staticmethod
    def load(sources: list[str]) -> Iterable[Sub]:
        for path in sources:
            if os.path.isfile(path):
                try:
                    for caption in webvtt.from_srt(path):
                        yield Sub(
                            start=time(*caption.start_time.to_tuple()),
                            end=time(*caption.end_time.to_tuple()),
                            text=caption.text,
                            source=path,
                            source_type="srt",
                        )
                except MalformedCaptionError as e:
                    raise InvalidSource from e
            else:
                raise InvalidSource(f"File {path} not found")
