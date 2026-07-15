FROM python:latest

RUN apt-get update && apt-get install -y \
    tmux \
    asciinema \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir \
    pytest==8.4.1 \
    pytest-json-ctrf==0.3.5

WORKDIR /app

COPY environment/access.log /app/access.log
COPY solution/solve.py /app/solve.py
COPY solution/solve.sh /app/solve.sh
COPY tests /app/tests

CMD ["sleep", "infinity"]
