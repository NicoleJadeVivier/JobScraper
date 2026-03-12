import sqlite3
from typing import List, Dict, Any

DB_PATH = "jobs.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def create_jobs_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            job_id TEXT UNIQUE NOT NULL,
            title TEXT NOT NULL,
            company TEXT NOT NULL,
            location TEXT,
            source TEXT,
            link TEXT
        )
    """)

    conn.commit()
    conn.close()


def insert_job(job: Dict[str, Any]):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT OR IGNORE INTO jobs (job_id, title, company, location, source, link)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        job["job_id"],
        job["title"],
        job["company"],
        job.get("location"),
        job.get("source"),
        job.get("link"),
    ))

    conn.commit()
    conn.close()


def insert_jobs(jobs: List[Dict[str, Any]]):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.executemany("""
        INSERT OR IGNORE INTO jobs (job_id, title, company, location, source, link)
        VALUES (?, ?, ?, ?, ?, ?)
    """, [
        (
            job["job_id"],
            job["title"],
            job["company"],
            job.get("location"),
            job.get("source"),
            job.get("link"),
        )
        for job in jobs
    ])

    conn.commit()
    conn.close()


def get_all_jobs():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, job_id, title, company, location, source, link
        FROM jobs
    """)

    rows = cursor.fetchall()
    conn.close()
    return rows