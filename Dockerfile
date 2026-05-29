FROM fedora

RUN dnf update
RUN dnf install -y python3 python3-flask python3-pip python3-pytz

COPY . /opt/source-code

WORKDIR /opt/source-code

ENV FLASK_APP=app.py

ENTRYPOINT ["flask", "run", "--host=0.0.0.0", "--port=5000"]
