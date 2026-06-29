FROM python:3.13-alpine
WORKDIR /app
RUN apk add --no-cache ffmpeg
COPY req.txt .
RUN --mount=type=cache,id=custom-pip,target=/root/.cache/pip \
    pip install -r req.txt
COPY . .
CMD ["python3", "main.py"]