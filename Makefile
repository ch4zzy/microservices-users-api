.PHONY: build up down

build:
	docker build -t user-api .

up:
	docker run -p "5000:5000" user-api