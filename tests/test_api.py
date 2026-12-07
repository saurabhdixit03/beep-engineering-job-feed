from app import app
from jobfeed.feed import is_fresher


def test_jobs_endpoint_returns_json():
    client = app.test_client()

    response = client.get("/jobs")

    assert response.status_code == 200
    assert response.content_type == "application/json"
    assert isinstance(response.json, list)


def test_jobs_endpoint_filters_by_city_and_role():
    client = app.test_client()

    response = client.get("/jobs?city=Pune&q=analyst")

    assert response.status_code == 200

    jobs = response.json
    assert len(jobs) == 1
    assert jobs[0]["city"] == "Pune"
    assert "analyst" in jobs[0]["title"].lower()


def test_jobs_endpoint_returns_newest_first():
    client = app.test_client()

    response = client.get("/jobs")
    dates = [job["posted_on"] for job in response.json]

    assert dates == sorted(dates, reverse=True)


def test_jobs_endpoint_filters_freshers_by_default():
    client = app.test_client()

    response = client.get("/jobs")

    assert response.status_code == 200
    assert all(is_fresher(job) for job in response.json)
