"""
deactivate
rm -fr .venv/ __pycache__/
rm *.pyc
"""

"""
python -m venv .venv
export PATH="./.venv/bin:$PATH"

source .venv/bin/activate
pip install --upgrade pip

pip install searxng-wrapper
pip install pystringtoolkit

pip install orjson
pip install timer
pip install codetiming
pip freeze > requirements.txt
"""

"""
pip install -r requirements.txt
python main.py
"""

import asyncio
import json
import api_search_searxng_wrapper as api_search
import api_search_searxng_space as api_searxng_info

async def main() :
    result_sync = api_search.search(
                                    "Aspire docker"
                                    )

    result_async = await api_search.search_async(
                                                "Aspire Python"
                                                )

    print("=" * 120)
    print(json.dumps(result_sync, indent=2))
    print("=" * 120)
    print(json.dumps(result_async, indent=2))




if __name__ == "__main__":

    asyncio.run(main())
