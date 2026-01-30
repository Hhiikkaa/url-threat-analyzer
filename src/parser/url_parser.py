from urllib.parse import urlparse
import tldextract
import re

def parse_url(url: str) -> dict:
    result = {}

    parsed = urlparse(url)

    result["scheme"] = parsed.scheme
    result["netloc"] = parsed.netloc
    result["path"] = parsed.path
    result["query"] = parsed.query
    result["hostname"] = parsed.hostname
    result["port"] = parsed.port

    extract = tldextract.extract(url)

    result["subdomain"] = extract.subdomain
    result["domain"] = extract.domain
    result["suffix"] = extract.suffix

    result["uses_ip"] = bool(re.match(
        r"^\d{1,3}(\.\d{1,3}){3}$",
        parsed.hostname or ""
    ))

    result["url_length"] = len(url)
    result["has_at_symbol"] = "@" in url
    result["has_double_slash"] = url.count("//") > 1

    return result

