from django.conf import settings
from permit import Permit
import ssl


def get_permit_client():
    """
    Get Permit client with SSL verification disabled for development.
    Note: SSL verification is disabled to avoid certificate issues on macOS.
    For production, enable SSL verification properly.
    """
    pdp_url = settings.PERMIT_PDP_URL
    api_key = settings.PERMIT_API_KEY
    if not api_key:
        raise ValueError("PERMIT_API_KEY was not set in django settings.")
    
    # Create SSL context that doesn't verify certificates (for development only)
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    return Permit(
        pdp=pdp_url,
        token=api_key,
        # Pass SSL context directly
        ssl_context=ssl_context
    )


# Lazy initialization - only create when accessed
_permit_client = None

def get_client():
    global _permit_client
    if _permit_client is None:
        _permit_client = get_permit_client()
    return _permit_client


# For backward compatibility
class PermitClientProxy:
    """Proxy that lazily initializes the permit client"""
    def __getattr__(self, name):
        return getattr(get_client(), name)


permit_client = PermitClientProxy()