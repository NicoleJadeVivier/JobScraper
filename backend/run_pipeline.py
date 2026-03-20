from scraper import scrape_fake_jobs
from database import create_jobs_table, insert_jobs, get_all_jobs


def main():
    # 1. Create table (only runs if it doesn't exist)
    create_jobs_table()

    # 2. Scrape jobs
    jobs = scrape_fake_jobs()
    print(f"Scraped {len(jobs)} jobs")

    # 3. Insert into database
    insert_jobs(jobs)
    print("Jobs inserted into database")

    # 4. Verify by reading from DB
    saved_jobs = get_all_jobs()
    print(f"Total jobs in DB: {len(saved_jobs)}")

    for job in saved_jobs[:5]:
        print(job)


if __name__ == "__main__":
    main()