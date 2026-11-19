# Decisions

| Date | Decision | Why |
|---|---|---|
| 11-18-2026 | Its own repo, separate from aws-platform | No AWS in it, one link for containers and Kubernetes, and its pipeline stays away from the repo that can deploy into AWS |
| 11-18-2026 | GitHub Codespaces for Docker and the practice cluster | Runs in a browser, so nothing to install and I can build from any machine |
| 11-18-2026 | Codespaces idle timeout of 5 minutes | Free hours only count while a codespace runs, so a short timeout wastes the least when I get pulled away |
| 11-18-2026 | No payment method on GitHub | Running out of free hours stops Codespaces instead of billing me |
