from importlib.metadata import entry_points, version


def test_certbot_route53_plugin_is_registered():
    plugins = {ep.name for ep in entry_points(group="certbot.plugins")}
    assert "dns-route53" in plugins


def test_certbot_and_route53_plugin_versions_match():
    assert version("certbot") == version("certbot-dns-route53")
