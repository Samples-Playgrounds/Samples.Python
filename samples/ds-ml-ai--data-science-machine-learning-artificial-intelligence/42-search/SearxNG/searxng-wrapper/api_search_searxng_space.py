import requests

import os
from pathlib import Path

import traceback
import orjson
import datetime
import time
from time import perf_counter
from time import perf_counter_ns
     # from timer import timer

library_name = "searxng_wrapper"


#@timer()
def search_searxng_space_instances_json (
                                                ):
                                                   # -> str[]:
    """
    """
    feed = requests.get("https://searx.space/data/instances.json", timeout=10).json()

    for url, info in feed["instances"].items():
        if info.get("network_type") == "normal" and info.get("uptime", {}).get("uptimeDay", 0) > 95:
            try:
                r = requests.get(f"{url}search", params={"q": "test", "format": "json"}, timeout=5)
                if r.status_code == 200 and "results" in r.json():
                    print(f"JSON enabled: {url}")
            except Exception:
                pass
