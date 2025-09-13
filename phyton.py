import os
import requests
from urllib.parse import urlparse

# Prompt user for image URL
image_url = input("Enter the image URL: ").strip()

# Directory to save the image
directory = "fetched-image"

# Create directory if it doesn't exist
os.makedirs(directory, exist_ok=True)

try:
    # Fetch the image
    response = requests.get(image_url, timeout=10)
    response.raise_for_status()  # Raise HTTPError for bad responses

    # Extract filename from URL or generate one
    parsed_url = urlparse(image_url)
    filename = os.path.basename(parsed_url.path)
    if not filename:
        filename = "downloaded_image.jpg"  # Default filename if none found

    # Full path to save the image
    file_path = os.path.join(directory, filename)

    # Save the image in binary mode
    with open(file_path, "wb") as f:
        f.write(response.content)

    print(f"Image successfully saved to: {file_path}")

except requests.exceptions.HTTPError as http_err:
    print(f"HTTP error occurred: {http_err}")
except requests.exceptions.ConnectionError:
    print("Error: Failed to connect to the URL. Please check your internet or URL.")
except requests.exceptions.Timeout:
    print("Error: The request timed out.")
except requests.exceptions.RequestException as err:
    print(f"An error occurred: {err}")
except Exception as e:
    print(f"Unexpected error: {e}")