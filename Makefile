run:
	uvicorn main:app --reload --port 8000

install:
	pip install -r requirements.txt

install-dev:
	pip install -r requirements-dev.txt

test:
	pytest tests/

lint:
	flake8 app/
	black app/ --check

format:
	black app/

key:
	python scripts/create_api_key.py
