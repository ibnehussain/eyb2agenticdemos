from app import app as application, create_app


def test_homepage_renders_weather_dashboard():
    app = create_app()

    response = app.test_client().get("/")

    assert response.status_code == 200
    assert b"<title>Weather Dashboard</title>" in response.data


def test_health_endpoint_returns_ok_status():
    response = create_app().test_client().get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_version_endpoint_returns_version():
    response = create_app().test_client().get("/version")

    assert response.status_code == 200
    assert response.get_json() == {"version": "1.0.0"}


def test_weather_blueprint_is_registered():
    app = create_app()

    response = app.test_client().get("/api/weather")

    assert response.status_code == 400
    assert response.get_json() == {"error": "City parameter is required"}


def test_module_level_app_serves_homepage():
    response = application.test_client().get("/")

    assert response.status_code == 200


def test_homepage_static_assets_are_available():
    client = create_app().test_client()

    for asset_path in ("css/style.css", "js/app.js"):
        response = client.get(f"/static/{asset_path}")
        assert response.status_code == 200
