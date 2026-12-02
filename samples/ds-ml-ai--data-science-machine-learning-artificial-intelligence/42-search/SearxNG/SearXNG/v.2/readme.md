
```shell
docker build -t searxng-minimal .
docker run --rm -p 8080:8080 searxng-minimal
```

test:

    http://localhost:8080/search?q=.NET

    http://localhost:8080/search?format=json&q=.NET

    http://localhost:8080/search?format=json&q=.NET


```shell
docker build --tag 'searxng-minimal' .

docker run 'searxng-minimal'

docker run --detach 'searxng-minimal'
```

