#!/bin/bash

LIBRARY=searxng-wrapper
figlet $LIBRARY
figlet start

pwd

deactivate
rm -fr .venv/ __pycache__/
rm *.pyc


python -m venv .venv

source .venv/bin/activate
.venv/bin/pip install --upgrade pip

.venv/bin/pip install searxng-wrapper
.venv/bin/pip install pystringtoolkit

.venv/bin/pip install orjson
.venv/bin/pip install timer
.venv/bin/pip install codetiming
.venv/bin/pip freeze > requirements.txt

cp \
    ./patch/client.py \
    .venv/lib/python3.14/site-packages/searxng_wrapper/
.venv/bin/python main.py

pwd
figlet stop
figlet $LIBRARY
