import requests
import json


class GetRequester:
    # A class for making GET HTTP requests

    def __init__(self, url):
        # Store the URL passed to the class
        self.url = url

    def get_response_body(self):
        # Send a GET request to the URL
        response = requests.get(self.url)

        # Return the response body as bytes
        return response.content

    def load_json(self):
        # Get the response body
        response_body = self.get_response_body()

        # Convert the JSON bytes into Python objects
        return json.loads(response_body)