#   

```shell
export SEARXNG_URL=https://127.0.0.1:8888
curl \
    -s \
    --max-time 10 \
        "${SEARXNG_URL}/search?q=test&format=json" | head -c 200

# Text search (JSON output)
curl \
    -s \
    --max-time 10 \
    "${SEARXNG_URL}/search?q=python+async+programming&format=json&engines=google,bing&limit=10"

# With Safesearch off
curl \
    -s \
    --max-time 10 \
        "${SEARXNG_URL}/search?q=example&format=json&safesearch=0"

# Specific categories (general, news, science, etc.)
curl \
    -s \
    --max-time 10 \
        "${SEARXNG_URL}/search?q=AI+news&format=json&categories=news"


```
*   https://github.com/searxng/searxng/blob/master/docs/dev/search_api.rst

*   https://medium.com/@gabrielrodewald/run-searxng-locally-to-keep-your-ai-data-private-free-create-custom-agentic-tools-e8f4b5592082

*   https://hermes-agent.nousresearch.com/docs/user-guide/skills/optional/research/research-searxng-search

https://stackoverflow.com/questions/79043814/error-while-enabling-the-searxng-as-web-search-engine-in-open-web-ui
