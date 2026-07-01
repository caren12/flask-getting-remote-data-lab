# GetRequester

## Description

This project demonstrates how to create a reusable Python class for making HTTP GET requests and loading JSON data from an API endpoint.

## Features

- Makes HTTP GET requests
- Retrieves response body
- Converts JSON into Python objects
- Easy to reuse in Flask applications

## Installation

Clone the repository.

```bash
git clone <repository-url>
```

Install dependencies.

```bash
pipenv install
```

Activate the virtual environment.

```bash
pipenv shell
```

## Usage

Run

```bash
python test.py
```

The application will request data from

https://learn-co-curriculum.github.io/json-site-example/endpoints/people.json

and display the results.

## Example

```python
requester = GetRequester(URL)

print(requester.get_response_body())

print(requester.load_json())
```

## Technologies

- Python
- Requests
- JSON