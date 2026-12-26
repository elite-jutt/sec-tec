import re
import sys
from urllib.parse import quote_plus, unquote
import requests

if len(sys.argv) < 2:
    print("Usage: python scripts/find_free_alt.py <tool_or_platform>")
    print('Example: python scripts/find_free_alt.py "open source video editor"')
    sys.exit(1)

query_target = " ".join(sys.argv[1:]).strip()
search_query = f"{query_target} free open source alternative"
url = f"https://html.duckduckgo.com/html/?q={quote_plus(search_query)}"

headers = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/124.0 Safari/537.36"
}

try:
    r = requests.get(url, headers=headers, timeout=12)
    r.raise_for_status()
    matches = re.findall(
        r'<a[^>]*class="result__a"[^>]*href="([^"]+)"[^>]*>(.*?)</a>',
        r.text,
        flags=re.S,
    )
    print(f"Target: {query_target}")
    print(f"Query: {search_query}\n")
    if not matches:
        print("No results found. Try different keywords.")
        sys.exit(0)

    seen = 0
    for href, title_html in matches:
        title = re.sub(r"<.*?>", "", title_html).strip()
        clean_url = href
        m_uddg = re.search(r"uddg=([^&]+)", href)
        if m_uddg:
            clean_url = unquote(m_uddg.group(1))
        if not clean_url.startswith("http"):
            continue
        seen += 1
        print(f"{seen}. {title}")
        print(f"   {clean_url}")
        if seen >= 8:
            break
except requests.RequestException as e:
    print(f"Request failed: {e}")
