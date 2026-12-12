FROM ghcr.io/home-assistant/base:latest

RUN apk add --no-cache python3 py3-pip py3-numpy

COPY app/requirements.txt /app/requirements.txt
RUN python3 -m venv --system-site-packages /venv \
 && /venv/bin/pip install --no-cache-dir -r /app/requirements.txt

COPY app /app
COPY run.sh /
RUN chmod a+x /run.sh

CMD [ "/run.sh" ]