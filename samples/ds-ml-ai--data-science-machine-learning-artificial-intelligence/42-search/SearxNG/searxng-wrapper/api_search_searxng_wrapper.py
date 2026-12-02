import asyncio

from searxng_wrapper import SearxngWrapper

async def search_async(
                        query : str,
                        base_url="http://127.0.0.1:48888/",
                        ) :

    client = SearxngWrapper(base_url=base_url)

    result = await client.asearch(
                                    q=query
                                )

    query, number_of_results, results = result
    return {
        "query": query,
        "number_of_results": number_of_results,
        "results": [_json_value(r) for r in results],
    }

def search(
            query : str,
            base_url="http://127.0.0.1:48888/"
            ) :

    client = SearxngWrapper(
                                base_url
                            )

    result = client.search(
                            q=query
                            )

    query, number_of_results, results = result
    return {
        "query": query,
        "number_of_results": number_of_results,
        "results": [_json_value(r) for r in results],
    }

def _json_value(value):
    """Convert a search result to a JSON-compatible value."""
    if hasattr(value, "model_dump"):
        return _json_value(value.model_dump(mode="python"))
    if isinstance(value, dict):
        return {key: _json_value(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_json_value(item) for item in value]
    return value
