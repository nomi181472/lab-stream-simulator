"""
Runtime host network interface & LAN IP detection utilities.
Discovers whether the host is connected via Wi-Fi or Ethernet and resolves
the active LAN IPv4 address dynamically so stream URLs work across the network
without manual configuration.
"""

import socket
from typing import Any, Dict, List, Optional

import psutil


_VIRTUAL_KEYWORDS = (
    "loopback",
    "docker",
    "veth",
    "br-",
    "wsl",
    "vethernet",
    "hyper-v",
    "vmware",
    "vmnet",
    "vbox",
    "virtual",
    "tailscale",
    "zerotier",
    "bluetooth",
    "isatap",
    "teredo",
    "tun",
    "tap",
    "wg",
)

_WIFI_KEYWORDS = (
    "wi-fi",
    "wifi",
    "wlan",
    "wireless",
    "802.11",
    "airport",
    "wlp",
)

_ETHERNET_KEYWORDS = (
    "ethernet",
    "eth",
    "enp",
    "eno",
    "ens",
    "lan",
)


def classify_interface(name: str) -> str:
    """Classify a network interface name as Wi-Fi, Ethernet, Virtual, or Network."""
    low = (name or "").strip().lower()
    if any(kw in low for kw in _WIFI_KEYWORDS):
        return "Wi-Fi"
    if any(kw in low for kw in _VIRTUAL_KEYWORDS):
        return "Virtual"
    if any(kw in low for kw in _ETHERNET_KEYWORDS) or low in ("en0", "en1", "en2"):
        return "Ethernet"
    return "Network"


def _is_usable_ipv4(ip: str) -> bool:
    """Return True if ip is a non-loopback, non-link-local IPv4 address."""
    if not ip or ip == "0.0.0.0":
        return False
    if ip.startswith("127.") or ip.startswith("169.254."):
        return False
    return True


def _get_outbound_ip() -> Optional[str]:
    """Ask the OS routing table for the primary outbound IPv4 address."""
    for target in (("8.8.8.8", 80), ("1.1.1.1", 80), ("10.255.255.255", 1)):
        sock = None
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            sock.settimeout(0.2)
            sock.connect(target)
            ip = sock.getsockname()[0]
            if _is_usable_ipv4(ip):
                return ip
        except Exception:
            continue
        finally:
            if sock is not None:
                try:
                    sock.close()
                except Exception:
                    pass
    return None


def detect_host_network() -> Dict[str, Any]:
    """
    Inspect active network adapters and return the primary LAN IP and interface metadata.

    Returns a dictionary with:
      - primary_ip: str (e.g. "192.168.1.42", falls back to "127.0.0.1")
      - interface_type: str ("Ethernet", "Wi-Fi", "Network", "Virtual", or "Loopback")
      - interface_name: str (OS adapter name)
      - interfaces: list of active IPv4 adapter dicts
    """
    interfaces: List[Dict[str, Any]] = []

    try:
        addrs = psutil.net_if_addrs()
        stats = psutil.net_if_stats()
    except Exception:
        addrs = {}
        stats = {}

    for if_name, addr_list in addrs.items():
        if_stat = stats.get(if_name)
        if if_stat is not None and not if_stat.isup:
            continue

        if_type = classify_interface(if_name)
        for addr in addr_list:
            if addr.family != socket.AF_INET:
                continue
            ip = addr.address
            if not _is_usable_ipv4(ip):
                continue
            interfaces.append(
                {
                    "name": if_name,
                    "type": if_type,
                    "ip": ip,
                    "is_primary": False,
                }
            )

    outbound_ip = _get_outbound_ip()
    primary: Optional[Dict[str, Any]] = None

    if outbound_ip:
        for iface in interfaces:
            if iface["ip"] == outbound_ip:
                primary = iface
                break

    if primary is None and interfaces:
        # Prefer physical Ethernet or Wi-Fi over Virtual adapters
        priority = {"Ethernet": 0, "Wi-Fi": 1, "Network": 2, "Virtual": 3}
        interfaces_sorted = sorted(interfaces, key=lambda x: priority.get(x["type"], 99))
        primary = interfaces_sorted[0]

    if primary is not None:
        primary["is_primary"] = True
        return {
            "primary_ip": primary["ip"],
            "interface_type": primary["type"],
            "interface_name": primary["name"],
            "interfaces": interfaces,
        }

    if outbound_ip:
        return {
            "primary_ip": outbound_ip,
            "interface_type": "Network",
            "interface_name": "default",
            "interfaces": [
                {
                    "name": "default",
                    "type": "Network",
                    "ip": outbound_ip,
                    "is_primary": True,
                }
            ],
        }

    return {
        "primary_ip": "127.0.0.1",
        "interface_type": "Loopback",
        "interface_name": "loopback",
        "interfaces": [],
    }


def get_advertised_host(configured_host: Optional[str] = None) -> str:
    """
    Resolve the host IP to advertise in generated stream URLs at runtime.
    Respects an explicit non-auto override, otherwise auto-detects the active LAN IP.
    """
    if configured_host and configured_host.strip().lower() not in ("", "auto", "0.0.0.0"):
        return configured_host.strip()

    from backend.app.shared.configuration.config import settings

    env_host = (settings.ADVERTISED_HOST or "").strip()
    if env_host and env_host.lower() not in ("auto", "0.0.0.0"):
        return env_host

    return detect_host_network()["primary_ip"]
