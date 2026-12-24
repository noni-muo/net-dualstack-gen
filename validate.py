import ipaddress
from typing import Any


def validate_site(site: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    name = site.get("name", "<unknown>")

    for key in ("asn_local", "asn_peer"):
        asn = site.get(key)
        if not isinstance(asn, int) or not (1 <= asn <= 4294967295):
            errors.append(f"[{name}] Invalid {key}: {asn}")

    try:
        ipaddress.IPv4Interface(site["ipv4_local"])
    except Exception:
        errors.append(f"[{name}] Invalid ipv4_local: {site.get('ipv4_local')}")

    try:
        ipaddress.IPv6Interface(site["ipv6_local"])
    except Exception:
        errors.append(f"[{name}] Invalid ipv6_local: {site.get('ipv6_local')}")

    try:
        ipaddress.IPv4Address(site["ipv4_peer"])
    except Exception:
        errors.append(f"[{name}] Invalid ipv4_peer: {site.get('ipv4_peer')}")

    try:
        ipaddress.IPv6Address(site["ipv6_peer"])
    except Exception:
        errors.append(f"[{name}] Invalid ipv6_peer: {site.get('ipv6_peer')}")

    for pfx in site.get("prefixes_v4", []):
        try:
            ipaddress.IPv4Network(pfx, strict=True)
        except Exception:
            errors.append(f"[{name}] Invalid IPv4 prefix: {pfx}")

    for pfx in site.get("prefixes_v6", []):
        try:
            ipaddress.IPv6Network(pfx, strict=True)
        except Exception:
            errors.append(f"[{name}] Invalid IPv6 prefix: {pfx}")

    return errors
