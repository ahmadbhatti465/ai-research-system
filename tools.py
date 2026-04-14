from langchain.tools import tool
import requests
from bs4 import BeautifulSoup
from tavily import TavilyClient
import os
from rich import print
from dotenv import load_dotenv
load_dotenv()



tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def web_search(query: str)->str:
    """"Search the web for recent and reliable information on the topic. Return titles, urls and snippets"""
    results = tavily.search(query=query,max_results=5)
    out = []
    for r in results['results']:
        out.append(
            f"Title: {r['title']}\n"
            f"URL: {r['url']}\n"
            f"Snippet: {r['content']}\n"
        )
    return '\n'.join(out)

if __name__ == "__main__":
    print(web_search.invoke({"query":"What is the current state of AI?"}))


@tool
def scrap_url(url:str)->str:
    """Scrap and return clean text content from a given url for deeper reading"""
    try:
        response = requests.get(url, timeout=8, headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(response.content, 'html.parser')
        for tag in soup(['script','style','header','footer','nav','aside','form']):
            tag.decompose( )
        text = soup.get_text(separator="\n", strip=True)[:3000]
        return text
    except Exception as e:
        return str(e)

    print(scrap_url.invoke({"url":"https://en.wikipedia.org/wiki/Artificial_intelligence"}))