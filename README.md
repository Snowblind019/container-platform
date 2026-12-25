# Container Platform

A small API and Postgres, containerized, then built, scanned, and published by GitHub Actions.

## What's in it

| Area | Tools |
|---|---|
| Containers | Docker, Compose |
| Pipeline | GitHub Actions, Trivy, GHCR |

## Run it

```bash
./scripts/up.sh
```

It creates a database password, builds the image, starts everything, and checks that the app is ready.

## How the pipeline works

1. A pull request builds the image, checks that it runs, and scans it.
2. A push to `main` does the same, then publishes it to GHCR, tagged with the commit.
3. A High or Critical vulnerability that has a fix stops it before it's published.

## More

- [Decisions](docs/decisions.md)
- [Failure drills](docs/drills.md)
- [Screenshots](docs/evidence.md)

The API is a small stand-in so the containers have something real to run.
