import requests
from requests.models import PreparedRequest

def test_http_unix_preparation():
    url = "http+unix://%2Fvar%2Frun%2Fsocket/path"
    params = {'a': 'b'}
    req = requests.Request('GET', url=url, params=params)
    prep = req.prepare()
    print("Prepared URL:", prep.url)
    
    # In 2.12.2, it should NOT have params added because it skips preparation
    # In 2.12.3 (after fix), it SHOULD have params added: http+unix://%2Fvar%2Frun%2Fsocket/path?a=b

if __name__ == "__main__":
    test_http_unix_preparation()
