import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def explain_status(code):
    messages = {
        200: "OK - Request successful",
        201: "Created - Resource created successfully",
        400: "Bad Request",
        401: "Unauthorized",
        404: "Not found",
        500: "Internal Server Error"
    }
    return messages.get(code, "Unknown status code")


# GET /users - Print first 5 users
response = requests.get(f"{BASE_URL}/users")

if response.status_code == 200:
    users = response.json()

    for user in users[:5]:
        print(f"{user['id']} - {user['name']} - {user['email']}")


# POST /posts - Create a new post
post_data = {
    "title": "My First Post",
    "body": "This is a test post.",
    "userId": 1
}

response = requests.post(f"{BASE_URL}/posts", json=post_data)

print(f"POST: {response.status_code}, id: {response.json()['id']}")


# PUT /posts/1 - Update the entire post
put_data = {
    "id": 1,
    "title": "Updated Post",
    "body": "This post has been updated.",
    "userId": 1
}

put_response = requests.put(f"{BASE_URL}/posts/1", json=put_data)


# PATCH /posts/1 - Update part of the post
patch_data = {
    "title": "Partially Updated Post"
}

patch_response = requests.patch(
    f"{BASE_URL}/posts/1",
    json=patch_data
)


# DELETE /posts/1 - Delete the post
delete_response = requests.delete(f"{BASE_URL}/posts/1")

print(
    f"PUT: {put_response.status_code} | "
    f"PATCH: {patch_response.status_code} | "
    f"DELETE: {delete_response.status_code}"
)


# GET /posts/9999 - Check 404 status
response = requests.get(f"{BASE_URL}/posts/9999")

print(
    f"GET /posts/9999 -> {response.status_code} "
    f"{explain_status(response.status_code).split(' - ')[0]}"



    python
import requests
import os
import json
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Read API key from .env
API_KEY = os.getenv("API_KEY")

BASE_URL = "https://httpbin.org"


# Bonus: Safe GET function with 3 retries
def safe_get(url):
    for attempt in range(3):
        try:
            response = requests.get(url, timeout=5)
            response.raise_for_status()
            return response

        except requests.exceptions.Timeout:
            print(f"Timeout on attempt {attempt + 1}/3")

        except requests.exceptions.ConnectionError:
            print("Connection error. Please check your internet.")
            return None

        except requests.exceptions.HTTPError as e:
            print("HTTP error:", e)
            return None

    print("Failed after 3 attempts.")
    return None


try:
    # 1. Call headers API with API key
    headers = {
        "X-API-Key": API_KEY
    }

    response = requests.get(
        f"{BASE_URL}/headers",
        headers=headers,
        timeout=5
    )

    response.raise_for_status()

    data = response.json()

    received_key = data.get("headers", {}).get("X-Api-Key")

    print("Server received key:", received_key)


except requests.exceptions.Timeout:
    print("Request timed out.")

except requests.exceptions.ConnectionError:
    print("Connection error. Check your internet.")

except requests.exceptions.HTTPError as e:
    print("HTTP error:", e)


# 2. Test timeout with 3 seconds
try:
    response = requests.get(
        f"{BASE_URL}/delay/10",
        timeout=3
    )

    response.raise_for_status()

except requests.exceptions.Timeout:
    print("Timeout after 3 seconds: please try again")

except requests.exceptions.ConnectionError:
    print("Connection error. Please check your internet.")


# 3. Handle HTTP 500 error
try:
    response = requests.get(
        f"{BASE_URL}/status/500",
        timeout=5
    )

    response.raise_for_status()

except requests.exceptions.HTTPError:
    print("Server error 500 handled")

except requests.exceptions.Timeout:
    print("Request timed out.")

except requests.exceptions.ConnectionError:
    print("Connection error.")


# 4. Parse nested JSON using .get()
json_data = {
    "user": {
        "id": 1,
        "name": "John",
        "details": {
            "email": "john@example.com",
            "city": "Bangalore"
        }
    }
}

user = json_data.get("user", {})
details = user.get("details", {})

result = {
    "id": user.get("id"),
    "name": user.get("name"),
    "email": details.get("email"),
    "city": details.get("city")
}

# Save result to result.json
with open("result.json", "w") as file:
    json.dump(result, file, indent=4)

print("Nested JSON saved successfully to result.json")


# 5. Bonus: Test safe_get() with retries
print("\nTesting safe_get():")
safe_get(f"{BASE_URL}/delay/10")
)