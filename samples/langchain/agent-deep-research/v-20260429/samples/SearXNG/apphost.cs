#!/usr/bin/env dotnet run

/*
dotnet dev-certs https --clean
dotnet dev-certs https

podman system connection list
podman machine init
podman machine start

export ASPIRE_CONTAINER_RUNTIME=podman ; aspire run apphost.cs



*/

#:sdk Aspire.AppHost.Sdk@13.4.6
#:package Aspire.Hosting.Docker@13.3.3

using Aspire.Hosting;
using Aspire.Hosting.ApplicationModel;

var builder = DistributedApplication.CreateBuilder(args);

IResourceBuilder<Aspire.Hosting.ApplicationModel.ContainerResource> app_searxng_container;
IResourceBuilder<Aspire.Hosting.ApplicationModel.ContainerResource> app_searxng_dockerfile;

app_searxng_container = builder
                            .AddContainer
                                    (
                                        "app-searxng-container",
                                        "docker.io/searxng/searxng",
                                        "latest"
                                    )
                                    .WithArgs
                                            (
                                            "-p", "8888:8080"
                                            )
                                    .WithHttpsEndpoint
                                                    (
                                                        port: 8080,
                                                        env: "PORT",
                                                        name: "http",
                                                        targetPort: 8888
                                                    );

app_searxng_dockerfile = builder
                            .AddContainer
                                    (
                                        "app-searxng-dockerfile",
                                        "./"
                                    );

builder.Build().Run();
