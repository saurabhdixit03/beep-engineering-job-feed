from jobfeed.feed import search


def sample_jobs():
    return [
        {
            "id": "1",
            "title": "Data Analyst",
            "company": "Acme",
            "city": "Pune",
            "experience": "0-2 yrs",
            "posted_on": "2026-11-13",
            "url": "https://example.com/1",
        },
        {
            "id": "2",
            "title": "Senior Java Developer",
            "company": "Beta",
            "city": "Mumbai",
            "experience": "5+ years",
            "posted_on": "2026-11-20",
            "url": "https://example.com/2",
        },
        {
            "id": "3",
            "title": "Junior Data Analyst",
            "company": "Gamma",
            "city": "Pune",
            "experience": "Fresher",
            "posted_on": "2026-11-25",
            "url": "https://example.com/3",
        },
    ]


def test_search_filters_city_case_insensitively():
    results = search(sample_jobs(), city="pUnE")
    assert len(results) == 2


def test_search_matches_role_case_insensitively():
    results = search(sample_jobs(), role_contains="ANALYST")
    assert len(results) == 2


def test_search_returns_only_freshers_by_default():
    results = search(sample_jobs())
    assert all(job["experience"] != "5+ years" for job in results)


def test_search_can_include_non_fresher_jobs():
    results = search(sample_jobs(), fresher_only=False)
    assert len(results) == 3


def test_search_sorts_newest_first():
    results = search(sample_jobs(), fresher_only=False)
    dates = [job["posted_on"] for job in results]
    assert dates == sorted(dates, reverse=True)


def test_search_combines_city_and_role_filters():
    results = search(
        sample_jobs(),
        city="Pune",
        role_contains="analyst",
    )
    assert len(results) == 2
    assert all(job["city"] == "Pune" for job in results)
