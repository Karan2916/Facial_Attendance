import os
from typing import Mapping, Optional


def get_mongodb_uri(environ: Optional[Mapping[str, str]] = None) -> str:
    values = os.environ if environ is None else environ
    uri = values.get("MONGODB_URI", "").strip()
    if not uri:
        raise RuntimeError("The MONGODB_URI environment variable is required.")
    return uri
