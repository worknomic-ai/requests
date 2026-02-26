## Environment Compatibility

Proxy environment variable management is critical for test stability. Global clearing of proxy variables in the Makefile causes regressions in proxy-specific tests, while explicit `NO_PROXY` configuration is required for others. Additionally, the coverage plugin is incompatible with Python 3.12 and must be disabled in the build configuration.
