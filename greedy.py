def job_scheduling(jobs):
    # Sort jobs by descending profit
    jobs.sort(key=lambda x: x[2], reverse=True)

    max_deadline = max(job[1] for job in jobs)
    schedule = [None] * max_deadline
    total_profit = 0

    for job in jobs:
        job_id, deadline, profit = job
        for slot in range(deadline - 1, -1, -1):
            if schedule[slot] is None:
                schedule[slot] = job_id
                total_profit += profit
                break

    print("Scheduled Jobs:", schedule)
    print("Total Profit:", total_profit)

# Example usage
if __name__ == "__main__":
    jobs = [
        ('J1', 2, 100),
        ('J2', 1, 19),
        ('J3', 2, 27),
        ('J4', 1, 25),
        ('J5', 3, 15)
    ]
    job_scheduling(jobs)