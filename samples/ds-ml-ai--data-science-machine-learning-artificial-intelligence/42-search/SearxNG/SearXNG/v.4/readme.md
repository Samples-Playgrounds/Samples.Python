Root cause: your Aspire endpoint is mapped to the wrong container port.
apphost.cs uses .WithHttpEndpoint(port: 48888, targetPort: 48888), but inside the container SearXNG is actually listening on 8080 (netstat in container shows :::8080, and wget http://127.0.0.1:8080/ returns HTML). So http://localhost:48888 ends up forwarding to container :48888 where nothing listens, which is why you get empty replies.

Port mapping explanation (AppHost ↔ Dockerfile):  

• port in WithHttpEndpoint = host-facing port (what you open in browser).  
• targetPort = port inside the container that must match the app listener.  
• EXPOSE in Dockerfile is metadata; it does not make the app listen there.

So for current SearXNG image behavior, use targetPort: 8080 (and preferably EXPOSE 8080 for clarity).
Also, your logs show many invalid engines from settings.yml (missing engine modules); that won’t stop startup, but it can break some search providers.


https://github.com/searxng/searxng/blob/master/searx/settings.yml
