
https://github.com/arosyihuddin/searxng-wrapper

```shell
pip install searxng-wrapper
```

```python
from searxng_wrapper import SearxngWrapper
import asyncio

async def main():
    client = SearxngWrapper(
        base_url="https://www.isci.si/",
    )

    result = await client.asearch(
        q="SearXNG"
    )
    print(result)

if __name__ == "__main__":
    asyncio.run(main())
```

synchronous:

```python
if __name__ == "__main__":
    client = SearxngWrapper(
        base_url="https://www.isci.si/",
    )

    result = client.search(
        q="SearXNG"
    )

    print(result)
```
