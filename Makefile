.PHONY: install test lint run docker-build docker-run clean

install:
	pip install --upgrade pip
	pip install -r requirements.txt

test:
	pytest tests/ -v

lint:
	flake8 . --count --max-complexity=10 --max-line-length=127 --statistics --exclude=.ipynb_checkpoints,venv,.venv

run:
	python app.py

docker-build:
	docker build -t car-price-predictor:latest .

docker-run:
	docker run -p 5000:5000 car-price-predictor:latest

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
