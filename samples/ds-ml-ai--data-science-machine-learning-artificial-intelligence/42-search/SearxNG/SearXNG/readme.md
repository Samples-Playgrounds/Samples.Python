
## Docker

```shell
export PORT_SEARXNG=48888
```

```shell
#        -d \
docker run \
    --name searxng \
        --rm \
        -p $PORT_SEARXNG:8080 \
            -v "./config/:/etc/searxng/" \
            -v "./data/:/var/cache/searxng/" \
            docker.io/searxng/searxng:latest

```

```shell
export PORT_SEARXNG=48888
open http://127.0.0.1:$PORT_SEARXNG
```

```
curl http://127.0.0.1:$PORT_SEARXNG/search?format=json&q=dinamo
curl -X POST http://127.0.0.1:$PORT_SEARXNG/search -d 'format=json&q=searxng'

curl -L \
    -X POST \
        -d 'q=searxng&format=json' http://127.0.0.1:$PORT_SEARXNG
```

## Docker Compose

```
open -a Docker
```

```
docker-compose up
```
