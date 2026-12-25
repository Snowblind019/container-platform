# Decisions

| Date | Decision | Why |
|---|---|---|
| 11-18-2026 | Its own repo, separate from aws-platform | No AWS in it, one link for containers and Kubernetes, and its pipeline stays away from the repo that can deploy into AWS |
| 11-18-2026 | GitHub Codespaces for Docker and the practice cluster | Runs in a browser, so nothing to install and I can build from any machine |
| 11-18-2026 | Codespaces idle timeout of 5 minutes | Free hours only count while a codespace runs, so a short timeout wastes the least when I get pulled away |
| 11-18-2026 | No payment method on GitHub | Running out of free hours stops Codespaces instead of billing me |
| 2026-12-25 | Small base image, built in two stages | Less in the image means less to attack, and the build stage gets thrown away |
| 2026-12-25 | App runs as user 10001, not root | If someone breaks into the app, they don't get root in the container |
| 2026-12-25 | Port published on 127.0.0.1 only | Only the machine it runs on can reach it |
| 2026-12-25 | Database on its own internal network | Only the containers that need the database can reach it, and it has no internet access |
| 2026-12-25 | Pipeline scans before it publishes | A bad image gets stopped before anyone can use it |
| 2026-12-25 | Actions pinned to a commit, not a version tag | A tag can be moved to different code, a commit can't |
