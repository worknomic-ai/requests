
import pytest
import requests
from requests.models import PreparedRequest

@pytest.mark.parametrize('url, params, expected', [
    ('http+unix://socket/path', {'a': 'b'}, 'http+unix://socket/path?a=b'),
    ('http+unix://socket/path', {'a': 'b', 'c': 'd'}, 'http+unix://socket/path?a=b&c=d'),
    ('http+custom://host:8080/path', {'query': 'space value'}, 'http+custom://host:8080/path?query=space+value'),
    ('http+custom://host/path?existing=1', {'new': '2'}, 'http+custom://host/path?existing=1&new=2'),
    ('HTTP+UNIX://socket/path', {'A': 'B'}, 'http+unix://socket/path?A=B'),
    ('http+custom-v1://host/path', {'p': 'v'}, 'http+custom-v1://host/path?p=v'),
    ('http+unix://socket/path', {'special': '&% '}, 'http+unix://socket/path?special=%26%25+'),
])
def test_qa_url_parameter_encoding_nonstandard_schemes(url, params, expected):
    """Verify that parameters are correctly encoded and appended for non-standard schemes starting with http."""
    req = requests.Request('GET', url, params=params)
    prep = req.prepare()
    assert prep.url == expected

def test_qa_encoding_reserved_characters():
    """Verify encoding of reserved characters in parameters for non-standard schemes."""
    url = 'http+unix://%2Ftmp%2Ftest.sock/path'
    params = {'quote': '"', 'ampersand': '&', 'plus': '+', 'space': ' '}
    # requests.utils.urlencode (used by _encode_params) uses quote_plus for values
    expected_params = 'quote=%22&ampersand=%26&plus=%2B&space=+'
    
    req = requests.Request('GET', url, params=params)
    prep = req.prepare()
    assert prep.url.endswith(expected_params) or prep.url.endswith(expected_params.replace('&', '&')) # Order might vary if not OrderedDict

def test_qa_multiple_parameters_merging():
    """Verify that multiple parameters are correctly merged with existing query strings."""
    url = 'http+unix://path?a=1&b=2'
    params = {'c': '3', 'd': '4'}
    req = requests.Request('GET', url, params=params)
    prep = req.prepare()
    assert prep.url == 'http+unix://path?a=1&b=2&c=3&d=4'
