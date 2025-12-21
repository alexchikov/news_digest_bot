FROM python:3.10
LABEL authors="aleks"

ADD . ~
WORKDIR ~

RUN apt update && \
    apt install python3-pip -y && \
    apt install python3-venv -y && \
    apt install python3-poetry -y && \
    poetry install --no-root && \
    chmod +x ./dockerfiles/bot_entrypoint.sh

ENTRYPOINT ["./dockerfiles/bot_entrypoint.sh"]