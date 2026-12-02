#!/bin/bash

export PORT_SEARXNG=48888

docker run \
    --name searxng \
        --rm \
        -p $PORT_SEARXNG:8080 \
            -v "./config/:/etc/searxng/" \
            -v "./data/:/var/cache/searxng/" \
            docker.io/searxng/searxng:latest
