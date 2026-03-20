from database import get_all_jobs


def main():
    jobs = get_all_jobs()

    print(f"Total jobs in database: {len(jobs)}")

    for job in jobs[:10]:
        print(job)


if __name__ == "__main__":
    main()