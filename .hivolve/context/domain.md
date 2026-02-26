## URL Handling

URL path normalization in `requests/models.py` is restricted to standard schemes. This limitation causes failures when using non-standard HTTP schemes in tests, indicating strict scheme validation logic.
