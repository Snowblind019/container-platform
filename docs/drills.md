# Failure drills

| Drill | What broke | Symptom | How I found it | Fix |
|---|---|---|---|---|
| 1 | The start command in the Dockerfile had the wrong app name | The app container exited right after starting | docker compose logs api said it couldn't find api in main | Changed main:api back to main:app |
| 2 | The app was taken off the database network | healthz worked but readyz said the database was unavailable | docker compose logs api said it couldn't resolve the host db | Added the backend network back in compose.yaml |
| 3 | Old base image in a pull request | The pipeline failed and nothing was published | The Scan step listed vulnerabilities that already have fixes | Closed the pull request and stayed on the current base image |
| 4 | The SQL file for the database table was missing | migrate stopped with exit 1 and the app never started | docker compose logs migrate said No such file or directory | Created the file and ran up.sh again |
