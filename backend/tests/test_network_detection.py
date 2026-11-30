"""
Tests for runtime host LAN IP & Wi-Fi / Ethernet interface detection.
"""

import socket
from types import SimpleNamespace
from unittest.mock import patch

import pytest
from httpx import ASGITransport, AsyncClient

from backend.app.main import app
from backend.app.shared.configuration.config import settings
from backend.app.shared.network import (
    classify_interface,
    detect_host_network,
    get_advertised_host,
)


def _addr(ip: str):
    return SimpleNamespace(family=socket.AF_INET, address=ip)


def _stat(isup: bool):
    return SimpleNamespace(isup=isup)


def test_classify_interface():
    assert classify_interface("Wi-Fi") == "Wi-Fi"
    assert classify_interface("wlan0") == "Wi-Fi"
    assert classify_interface("wlp2s0") == "Wi-Fi"
    assert classify_interface("Ethernet") == "Ethernet"
    assert classify_interface("eth0") == "Ethernet"
    assert classify_interface("enp3s0") == "Ethernet"
    assert classify_interface("vEthernet (WSL)") == "Virtual"
    assert classify_interface("docker0") == "Virtual"
    assert classify_interface("Loopback Pseudo-Interface 1") == "Virtual"


def test_detect_host_network_prefers_outbound_wifi():
    fake_addrs = {
        "Loopback Pseudo-Interface 1": [_addr("127.0.0.1")],
        "vEthernet (WSL)": [_addr("172.25.16.1")],
        "Wi-Fi": [_addr("192.168.1.55")],
        "Ethernet": [_addr("10.0.0.20")],
    }
    fake_stats = {
        "Loopback Pseudo-Interface 1": _stat(True),
        "vEthernet (WSL)": _stat(True),
        "Wi-Fi": _stat(True),
        "Ethernet": _stat(False),
    }

    with (
        patch("backend.app.shared.network.psutil.net_if_addrs", return_value=fake_addrs),
        patch("backend.app.shared.network.psutil.net_if_stats", return_value=fake_stats),
        patch("backend.app.shared.network._get_outbound_ip", return_value="192.168.1.55"),
    ):
        info = detect_host_network()

    assert info["primary_ip"] == "192.168.1.55"
    assert info["interface_type"] == "Wi-Fi"
    assert info["interface_name"] == "Wi-Fi"
    assert any(i["ip"] == "192.168.1.55" and i["is_primary"] for i in info["interfaces"])


def test_detect_host_network_offline_fallback_prefers_ethernet_over_virtual():
    fake_addrs = {
        "vEthernet (WSL)": [_addr("172.25.16.1")],
        "Ethernet": [_addr("192.168.100.199")],
    }
    fake_stats = {
        "vEthernet (WSL)": _stat(True),
        "Ethernet": _stat(True),
    }

    with (
        patch("backend.app.shared.network.psutil.net_if_addrs", return_value=fake_addrs),
        patch("backend.app.shared.network.psutil.net_if_stats", return_value=fake_stats),
        patch("backend.app.shared.network._get_outbound_ip", return_value=None),
    ):
        info = detect_host_network()

    assert info["primary_ip"] == "192.168.100.199"
    assert info["interface_type"] == "Ethernet"
    assert info["interface_name"] == "Ethernet"


def test_get_advertised_host_runtime_and_override(monkeypatch):
    monkeypatch.setattr(settings, "ADVERTISED_HOST", "auto")
    with patch(
        "backend.app.shared.network.detect_host_network",
        return_value={"primary_ip": "192.168.50.10", "interface_type": "Ethernet"},
    ):
        assert get_advertised_host() == "192.168.50.10"

    assert get_advertised_host("10.20.30.40") == "10.20.30.40"

    monkeypatch.setattr(settings, "ADVERTISED_HOST", "172.16.0.5")
    assert get_advertised_host() == "172.16.0.5"


@pytest.mark.asyncio
async def test_system_network_endpoint():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        res = await client.get("/api/v1/system/network")
        assert res.status_code == 200
        data = res.json()
        assert "primary_ip" in data
        assert "advertised_host" in data
        assert "interface_type" in data
        assert "interface_name" in data
        assert isinstance(data["interfaces"], list)
