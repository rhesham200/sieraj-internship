# Text processor

This project provides a simple text transformation utility that can convert text to uppercase, lowercase, or reverse it. It includes a reusable Python class and an API layer for applying different text operations.

## Features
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
- http://localhost:5000/text/transform   URL endpoint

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