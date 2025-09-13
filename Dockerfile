ARG BUILD_FROM
FROM $BUILD_FROM

ENV LANG C.UTF-8

RUN apk add --no-cache python3 py3-pip

RUN python3 -m venv /venv
RUN /venv/bin/pip install --upgrade pip

COPY run.sh /run.sh
COPY app /app

RUN /venv/bin/pip install -r /app/requirements.txt
RUN chmod a+x /run.sh

ENV PATH="/venv/bin:$PATH"

CMD ["/run.sh"]

