def test_health_returns_ok(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "healthy"}


def test_dashboard_renders_in_demo_mode(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"DEMO MODE" in response.data


def test_settings_page_renders(client):
    response = client.get("/settings")
    assert response.status_code == 200


def test_footer_shows_version_and_links(client):
    from app.version import __version__

    html = client.get("/").get_data(as_text=True)
    assert f'title="domainCtrl version" aria-label="domainCtrl version {__version__}">v{__version__}</span>' in html
    assert "https://brian.conway.im" in html
    assert "https://github.com/thebronway/domainCtrl/issues" in html
    assert "https://buymeacoffee.com/brianconway" in html
