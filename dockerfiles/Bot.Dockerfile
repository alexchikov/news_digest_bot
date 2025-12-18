FROM python:3.10
LABEL authors="aleks"

RUN apt update && \
    apt install python3-pip -y && \
    apt install python3-venv -y && \
    apt install python3-poetry -y

ADD . ~
WORKDIR ~

RUN poetry install --no-root

ENTRYPOINT ["poetry", "run", "python", "-m", "bot.main"]