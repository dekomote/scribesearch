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
            # We should fail early before models take over
            if not os.path.isfile(path):
                raise InvalidSource(f"File {path} not found")
            try:
                captions = webvtt.from_srt(path)
            except MalformedCaptionError as e:
                raise InvalidSource from e

        for path in sources:
            for caption in captions:
                yield Sub(
                    start=time(*caption.start_time.to_tuple()),
                    end=time(*caption.end_time.to_tuple()),
                    text=caption.text,
                    source=path,
                    source_type="srt",
                )
