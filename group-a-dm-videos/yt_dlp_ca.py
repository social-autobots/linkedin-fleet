#!/usr/bin/env python3
"""Run yt-dlp with the VM egress CA as the trust root.

Verification stays fully ON. The VM egress proxy presents certificates signed
by the egress CA at /run/hatch/egress-tls/ca-bundle.pem. This wrapper makes
Python's ssl and certifi use that bundle instead of the default bundle, which
does not contain the proxy CA. Nothing is bypassed; a bad certificate would
still fail. No --no-check-certificate anywhere.
"""
import ssl
import sys

CA_BUNDLE = "/run/hatch/egress-tls/ca-bundle.pem"

_orig_create_default_context = ssl.create_default_context


def _patched_create_default_context(*args, **kwargs):
    kwargs.setdefault("cafile", CA_BUNDLE)
    return _orig_create_default_context(*args, **kwargs)


ssl.create_default_context = _patched_create_default_context

try:
    import certifi

    certifi.where = lambda: CA_BUNDLE
except ImportError:
    pass

if __name__ == "__main__":
    from yt_dlp import main

    sys.exit(main())
