import requests

def test_nonstandard_http_schemes_params():
    test_cases = [
        ('http+unix://%2Ftmp%2Ftest.sock/get', {'a': 'b'}, 'http+unix://%2Ftmp%2Ftest.sock/get?a=b'),
        ('http+custom://example.com/path', {'key': 'val'}, 'http+custom://example.com/path?key=val'),
        ('HTTP+UNIX://%2Ftmp%2Ftest.sock/get', {'a': 'b'}, 'http+unix://%2Ftmp%2Ftest.sock/get?a=b'),
    ]

    for url, params, expected in test_cases:
        request = requests.Request('GET', url, params=params).prepare()
        print(f"URL: {url}, Params: {params}")
        print(f"Expected: {expected}")
        print(f"Actual:   {request.url}")
        assert request.url == expected
        print("PASS")

if __name__ == "__main__":
    try:
        test_nonstandard_http_schemes_params()
    except Exception as e:
        print(f"FAIL: {e}")
        import traceback
        traceback.print_exc()
        exit(1)
