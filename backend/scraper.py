import requests
from bs4 import BeautifulSoup
import hashlib


def generate_job_id(job):
    raw_string = "|".join([
        job.get("title", "").strip().lower(),
        job.get("company", "").strip().lower(),
        job.get("location", "").strip().lower(),
        job.get("source", "").strip().lower(),
    ])
    return hashlib.sha256(raw_string.encode("utf-8")).hexdigest()


def deduplicate_jobs(jobs):
    seen_ids = set()
    unique_jobs = []

    for job in jobs:
        job_id = job["job_id"]
        if job_id not in seen_ids:
            seen_ids.add(job_id)
            unique_jobs.append(job)

    return unique_jobs


def scrape_fake_jobs():
    url = "https://realpython.github.io/fake-jobs/"
    response = requests.get(url)

    if response.status_code != 200:
        raise Exception(f"Request failed with status {response.status_code}")

    soup = BeautifulSoup(response.text, "html.parser")
    jobs = []

    job_cards = soup.find_all("div", class_="card-content")

    for job in job_cards:
        title = job.find("h2", class_="title")
        company = job.find("h3", class_="company")
        location = job.find("p", class_="location")

        job_data = {
            "title": title.text.strip() if title else "",
            "company": company.text.strip() if company else "",
            "location": location.text.strip() if location else "",
            "source": "fake_jobs",
        }

        job_data["job_id"] = generate_job_id(job_data)
        jobs.append(job_data)

    return deduplicate_jobs(jobs)


if __name__ == "__main__":
    jobs = scrape_fake_jobs()
    print(f"Total unique jobs scraped: {len(jobs)}")
    for job in jobs[:5]:
        print(job)