.PHONY: install api ui test

install:
	python -m pip install -r requirements.txt

api:
	uvicorn api.main:app --reload

ui:
	streamlit run app/streamlit_app.py

test:
	pytest
