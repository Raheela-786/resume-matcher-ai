
import json
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path


def generate_dataset(seed=42):
    """Generate reproducible synthetic resume and job data."""

    rng = random.Random(seed)

    cities = [
        "Karachi", "Lahore", "Islamabad",
        "Sukkur", "Quetta", "Peshawar"
    ]

    skills = [
        "Python", "python ", "JAVA", "SQL",
        "Machine Learning", "machine learning",
        "Node.js", "NodeJS", "HTML", "CSS",
        "React", "TensorFlow", "Data Analysis",
        "Git", "C++", "Deep Learning"
    ]

    # 1. Generate 300 candidates
    candidates = []

    for i in range(300):
        years_exp = rng.choice(
            [0, 0, 0, 1, 2, 3, 4, 5, 6, 7, 8]
        )

        raw_skills = rng.sample(
            skills,
            k=rng.randint(1, 7)
        )

        candidates.append({
            "candidate_id": f"CAND-{i + 1:03d}",
            "city": rng.choice(cities),
            "years_exp": years_exp,
            "raw_skills": raw_skills,
            "resume_text": (
                f"Candidate with {years_exp} years of experience. "
                f"Skills include {', '.join(raw_skills)}."
            )
        })

    # 2. Generate 60 job postings
    job_titles = [
        "Python Developer",
        "AI Engineer",
        "Machine Learning Engineer",
        "Data Scientist",
        "Frontend Developer",
        "Backend Developer",
        "Software Engineer",
        "Data Analyst",
        "Full Stack Developer",
        "ML Research Assistant"
    ]

    jobs = []
    base_date = datetime(2026, 12, 26, tzinfo=timezone.utc)

    for i in range(60):
        required = rng.sample(skills, k=rng.randint(2, 4))
        preferred = rng.sample(skills, k=rng.randint(1, 3))

        created_date = base_date - timedelta(
            days=rng.randint(0, 182)
        )

        jobs.append({
            "job_id": f"JOB-{i + 1:03d}",
            "title": rng.choice(job_titles),
            "required_skills": required,
            "preferred_skills": preferred,
            "created_at": created_date.isoformat()
        })

    # 3. Generate 1,200 application outcomes
    outcomes = []

    all_pairs = [
        (candidate, job)
        for candidate in candidates
        for job in jobs
    ]

    selected_pairs = rng.sample(all_pairs, 1200)

    for candidate, job in selected_pairs:
        applied_date = base_date - timedelta(
            days=rng.randint(0, 182),
            seconds=rng.randint(0, 86399)
        )

        outcomes.append({
            "candidate_id": candidate["candidate_id"],
            "job_id": job["job_id"],
            "applied_at": applied_date.isoformat(),
            "shortlisted": rng.randint(0, 1)
        })

    return {
        "candidates": candidates,
        "jobs": jobs,
        "outcomes": outcomes
    }


def write_dataset(output_dir="data/synthetic", seed=42):
    """Save generated datasets as JSONL files."""

    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    dataset = generate_dataset(seed=seed)

    for name, records in dataset.items():
        file_path = output_path / f"{name}.jsonl"

        with file_path.open("w", encoding="utf-8", newline="\n") as file:
            for record in records:
                file.write(
                    json.dumps(
                        record,
                        sort_keys=True,
                        ensure_ascii=False
                    ) + "\n"
                )

    print("Dataset generated successfully!")
    print(f"Candidates: {len(dataset['candidates'])}")
    print(f"Jobs: {len(dataset['jobs'])}")
    print(f"Outcomes: {len(dataset['outcomes'])}")


if __name__ == "__main__":
    write_dataset()
