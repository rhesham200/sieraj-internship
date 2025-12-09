# Text processor

This project provides a simple text transformation utility that can convert text to uppercase, lowercase, or reverse it. It includes a reusable Python class and an API layer for applying different text operations.

## Features

### Text transformation API
- Convert text to uppercase

- Convert text to lowercase

- Reverse text characters

## Dependencies
- create a python virtual environment using venv `python -m venv .venv`
- Activate your virtual environment
- Install dependencies from requirements.txt using command `pip install -r requirements.txt`

## How to run the app
- `python app.py`

## Postman
- http://127.0.0.1:5000/text/transform   URL endpoint

### Request body
```
{ "text": "hello", "operation": "uppercase" }
```

### Response 200 ok
```
{ "result": "HELLO" }

```

### Response 400
```
{
    "error": "input required"
}



{
    "error": ""operation not defined""
}



{
    "error": "missing text"
}
```

### LLM API
- Accepts a prompt from the user
- Calls OpenAI API
- Returns generated text

### Docker Integration
- Fully containerized Flask application
- Exposes port 5000 for local development
- Easy to build and run on any machine

## Running with docker
### Build the docker image
- `docker build -t sieraj-internship .`

### Run the container
- `docker run -p 5000:5000 --env-file .env sieraj-intern-app`

## Postman
- http://127.0.0.1:5000/llm/query   URL endpoint

### Request body
```
{ "question": "Explain SOLID in simple terms." }
```

### Behavior
```
{ "answer": "..." }

```

### Response 400
```
{
    "error": "question required"
}

```

