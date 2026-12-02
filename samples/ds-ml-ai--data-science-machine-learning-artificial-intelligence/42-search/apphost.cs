#!/usr/bin/env -S dotnet --

// #!/usr/bin/env dotnet run
// https://learn.microsoft.com/en-us/dotnet/core/sdk/file-based-apps
// https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/tutorials/file-based-programs

/*
dotnet dev-certs https --clean
dotnet dev-certs https
dotnet dev-certs https --trust
*/

#:property TargetFramework=net11.0
#:property LangVersion=latest
#:property UseMultithreadedBuild=false
#:property BuildInParallel=false

#:package Aspire.Hosting.AppHost@17.0.0
#:package Aspire.Hosting.Dotnet@17.0.0

using Aspire.Hosting.Dotnet;


var builder = DistributedApplication.CreateBuilder(args);

IResourceBuilder<ContainerResource> app_docker_01_searxng;

app_docker_01_searxng = builder
                            .AddDockerfile("searxng", "./SearxNG/SearXNG/v.2/")
                            .WithHttpEndpoint(port: 48888, targetPort: 8080)
                            ;

builder.Build().Run();
