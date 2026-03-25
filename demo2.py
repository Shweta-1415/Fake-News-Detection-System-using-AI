import requests
from bs4 import BeautifulSoup

# Function to extract information from the provided URL
def extract_info(url):
    try:
        # Fetch the content from the URL
        response = requests.get(url)
        response.raise_for_status()  # Check for HTTP errors

        # Parse the HTML content
        soup = BeautifulSoup(response.content, 'html.parser')

        # Extract and print the title of the page
        title = soup.title.string if soup.title else 'No title found'
        print(f"Title: {title}")

        # Extract and print all paragraph text
        paragraphs = soup.find_all('p')
        for p in paragraphs:
            print(p.get_text())

    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")

# Example usage
url = 'https://www.yahoo.com/news/johnson-remove-george-washington-statue-212600977.html'  # Replace with your URL
extract_info(url)
