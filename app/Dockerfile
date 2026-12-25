FROM python:3.13.0-slim AS build
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

FROM python:3.13.0-slim
RUN python -m pip uninstall -y pip && useradd --uid 10001 --no-create-home app
COPY --from=build /install /usr/local
WORKDIR /app
COPY main.py .
ARG GIT_SHA=dev
ENV APP_VERSION=$GIT_SHA
USER 10001
EXPOSE 8000
HEALTHCHECK --interval=10s --timeout=3s CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://localhost:8000/healthz')"]
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]