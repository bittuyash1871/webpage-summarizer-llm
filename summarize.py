import requests
from bs4 import BeautifulSoup
import ollama

MODEL = "llama3.2"

class Website:
    def __init__(self, url):
        self.url = url
        response = requests.get(url)
        soup = BeautifulSoup(response.content, 'html.parser')

        self.title = soup.title.string if soup.title else "No title found"

        for irrelevant in soup.body(["script", "style", "img", "input"]):
            irrelevant.decompose()

        self.text = soup.body.get_text(separator="\n", strip=True)


system_prompt = """
You are an assistant that analyzes the contents of a website
and provides a short summary, ignoring navigation text.
Respond clearly.
"""


def user_prompt_for(website):
    return f"""
Website title: {website.title}

Content:
{website.text}

Please provide a short summary.
"""


def messages_for(website):
    return [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt_for(website)}
    ]


def summarize(url):
    website = Website(url)
    messages = messages_for(website)
    response = ollama.chat(model=MODEL, messages=messages)
    return response['message']['content']


if __name__ == "__main__":
    url = "https://jalammar.github.io/illustrated-transformer/"
    summary = summarize(url)

    print("\n=== SUMMARY ===\n")
    print(summary)
