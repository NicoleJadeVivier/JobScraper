from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional

from database import create_jobs_table, insert_jobs, get_all_jobs
from scraper import scrape_fake_jobs

app = FastAPI(
    title="Job Scraper API",
    description="API for scraping jobs and reading stored job data",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class Job(BaseModel):
    id: Optional[int]
    job_id: str
    title: str
    company: str
    location: Optional[str] = None
    source: Optional[str] = None
    link: Optional[str] = None


def _row_to_job(row):
    id_, job_id, title, company, location, source, link = row
    return {
        "id": id_,
        "job_id": job_id,
        "title": title,
        "company": company,
        "location": location,
        "source": source,
        "link": link,
    }


@app.on_event("startup")
def startup_event():
    create_jobs_table()


@app.get("/")
def root():
    return {"message": "Job Scraper API is running"}


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/jobs", response_model=List[Job])
def list_jobs(limit: int = 100, offset: int = 0):
    rows = get_all_jobs()
    jobs = [_row_to_job(row) for row in rows]
    return jobs[offset : offset + limit]


@app.get("/jobs/{id}", response_model=Job)
def get_job(id: int):
    rows = get_all_jobs()
    for row in rows:
        if row[0] == id:
            return _row_to_job(row)
    raise HTTPException(status_code=404, detail="Job not found")


@app.post("/scrape")
def scrape_and_store_jobs():
    before = len(get_all_jobs())
    scraped = scrape_fake_jobs()
    insert_jobs(scraped)
    after = len(get_all_jobs())

    return {
        "scraped": len(scraped),
        "inserted": max(0, after - before),
        "total_jobs": after,
    }