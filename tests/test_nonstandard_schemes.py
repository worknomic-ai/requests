# -*- coding: utf-8 -*-
import pytest
from requests.models import PreparedRequest

class TestNonStandardHttpSchemes:
    """
    Regression tests for URLs with schemes that begin with "http".
    """
    
    def test_parameter_appending_for_non_standard_http_schemes(self):
        # URLs like http+test://example.com?a=b have parameters correctly appended during preparation.
        url = 'http+test://example.com?a=b'
        params = {'c': 'd'}
        expected = 'http+test://example.com/?a=b&c=d'
        
        pr = PreparedRequest()
        pr.prepare_url(url, params)
        assert pr.url == expected

    def test_idna_encoding_for_non_standard_http_schemes(self):
        # URLs like http+test://ジェーピーニック.jp have the hostname IDNA-encoded.
        url = u'http+test://ジェーピーニック.jp'
        expected = 'http+test://xn--hckqz9bzb1cyrb.jp/'
        
        pr = PreparedRequest()
        pr.prepare_url(url, None)
        assert pr.url == expected

    def test_http_unix_percent_encoded_hostname(self):
        # Non-standard schemes with complex ASCII 'hostnames' (like percent-encoded paths in http+unix) 
        # do not trigger IDNA errors.
        url = 'http+unix://%2Ftmp%2Ftest.sock/path'
        params = {'key': 'val'}
        expected = 'http+unix://%2Ftmp%2Ftest.sock/path?key=val'
        
        pr = PreparedRequest()
        pr.prepare_url(url, params)
        assert pr.url == expected

    def test_standard_http_idna_regression(self):
        # Ensure standard http/https still work correctly with IDNA
        url = u'http://ジェーピーニック.jp'
        expected = 'http://xn--hckqz9bzb1cyrb.jp/'
        
        pr = PreparedRequest()
        pr.prepare_url(url, None)
        assert pr.url == expected
