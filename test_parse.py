from requests.packages.urllib3.util import parse_url

url = "http+unix://%2Fvar%2Frun%2Fsocket/path"
parsed = parse_url(url)
print(f"Scheme: {parsed.scheme}")
print(f"Host: {parsed.host}")
print(f"Path: {parsed.path}")
