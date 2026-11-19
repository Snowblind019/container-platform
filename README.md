# Container Platform

A small API and Postgres, containerized, built and scanned by GitHub Actions, and running on a hardened three-node k3s cluster at home.

**Status:** In progress

<!-- ![Cluster](docs/img/d3-cluster.png) -->

## What's in it

| Area | Tools |
|---|---|
| Containers | Docker, Compose |
| Pipeline | GitHub Actions, Trivy, GHCR |
| Cluster | k3s on KVM, practiced on k3d, Traefik, Flannel |
| Security | Pod Security, NetworkPolicy, RBAC, secrets encryption |

## Run it

## What I tested

- [Failure drills](docs/drills.md)
- [Request path, hop by hop](docs/packet-walk.md)
- [Screenshots](docs/evidence.md)
- [Decisions](docs/decisions.md)

## Known gaps

## Tested with
