# -*- coding: utf-8 -*-
import pytest
from requests.models import PreparedRequest
from requests.exceptions import InvalidURL

class TestIDNAFallback:
    """
    Verify that hostnames that are valid ASCII but might be rejected by strict IDNA encoding 
    are allowed through by the fallback mechanism, and wildcard hostnames are handled correctly.
    """
    
    def test_ascii_idna_fallback_underscore(self):
        # Hostnames with underscores are valid ASCII but fail strict IDNA encoding.
        # They should be allowed through by the fallback mechanism.
        url = 'http://test_host.example.com/'
        pr = PreparedRequest()
        pr.prepare_url(url, None)
        assert pr.url == url

    def test_ascii_idna_fallback_hyphen(self):
        # Hostnames starting/ending with hyphens might fail strict IDNA encoding.
        url = 'http://-host-.example.com/'
        pr = PreparedRequest()
        pr.prepare_url(url, None)
        assert pr.url == url

    def test_wildcard_hostname_rejection(self):
        # Wildcard hostnames (starting with *) that fail IDNA encoding 
        # should raise InvalidURL according to the logic in models.py.
        url = 'http://*.example.com/'
        pr = PreparedRequest()
        with pytest.raises(InvalidURL) as excinfo:
            pr.prepare_url(url, None)
        assert 'URL has an invalid label.' in str(excinfo.value)

    def test_non_ascii_idna_failure_rejection(self):
        # Non-ASCII hostnames that fail IDNA encoding should raise InvalidURL.
        # We use a hostname that is likely to fail IDNA encoding even with UTS#46.
        # Note: if it fails earlier in parse_url, it might raise a different InvalidURL message.
        url = u'http://tést_host.example.com/'
        pr = PreparedRequest()
        with pytest.raises(InvalidURL):
            pr.prepare_url(url, None)

    def test_valid_idna_encoding(self):
        # Valid IDNA encoding should still work correctly.
        url = u'http://ジェーピーニック.jp'
        expected = 'http://xn--hckqz9bzb1cyrb.jp/'
        pr = PreparedRequest()
        pr.prepare_url(url, None)
        assert pr.url == expected
