import json
import requests

url = "https://localhost:11434/api/chat"

# Define your payload (the data you want to send in the POST request)

payload = {
    "model": "gpt-4o",
    "messages": [
        {
            "role": "user",
            "content": "What is Python"
        }]
}

# send the POST request
response = requests.post(url, json=payload, verify=False)

# check the response status code
if response.status_code == 200:
    print("Request was successful!")
    # print the response content
    for line in response.iter_lines(decode_unicode=True):
        if line:
            try:
                decoded_line = line.decode("utf-8")
                json_data = json.loads(decoded_line)

                if "message" in json_data and "content" in json_data["message"]:
                    print(json_data["message"]["content"], end='')
                    
            except (json.JSONDecodeError, UnicodeDecodeError):
                print("Failed to decode line:", line)
    print()  # for a new line after the streamed content
else:
    print(f"Request failed with status code: {response.status_code}")
    print("Response content:", response.text)
