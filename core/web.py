"""Outgoing requests. Everything that can use HTTPS goes through here, so the operating
system checks the certificate, as it does for a browser."""

import ssl
import urllib.request

import truststore

CERTIFICATE_MESSAGE = ("Can't check the site's security certificate. Check the computer's date and time, "
                       "and any antivirus or VPN that inspects web traffic.")


def ssl_context():
    """Checks certificates with the operating system's own verifier (truststore).

    Python's own check misses Windows root certificates that Windows has not downloaded yet,
    and a built macOS app may have no certificate file at all."""
    return truststore.SSLContext(ssl.PROTOCOL_TLS_CLIENT)


def urlopen(request, timeout):
    return urllib.request.urlopen(request, timeout=timeout, context=ssl_context())


def is_certificate_error(error):
    """True when a failed request was stopped by the certificate check."""
    return isinstance(getattr(error, "reason", None) or error, ssl.SSLCertVerificationError)
