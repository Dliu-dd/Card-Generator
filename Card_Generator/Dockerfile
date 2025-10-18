FROM alpine:3.18.0

RUN apk add --no-cache python3 py3-pip sqlite

RUN pip3 install --upgrade pip && pip3 install flask

RUN mkdir -p /app
WORKDIR /app

COPY ./ /app
RUN sqlite3 Card_Generator.db < init.sql
RUN chown -R 1001:1001 /app

RUN adduser -D --shell /bin/sh -u 1001 cardgenerator
USER 1001

EXPOSE 80
ENTRYPOINT ["flask", "run", "--host=0.0.0.0", "-p", "80"]