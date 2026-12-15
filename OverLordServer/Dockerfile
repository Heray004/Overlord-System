FROM ghcr.io/home-assistant/base:latest

RUN apk add --no-cache python3 py3-pip py3-numpy py3-scipy py3-scikit-learn

COPY requirements.txt /app/requirements.txt
RUN python3 -m venv --system-site-packages /venv \
 && /venv/bin/pip install --no-cache-dir -r /app/requirements.txt

COPY . /app
WORKDIR /app
RUN chmod a+x /app/run.sh


CMD [ "/app/run.sh" ]