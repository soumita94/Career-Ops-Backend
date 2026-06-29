"""Search service for jobs."""

from sqlalchemy.orm import Session

from career_ops_backend.database.models import Job
from career_ops_backend.database.repository import JobRepository


def serialize_job(job: Job) -> dict[str, object]:
    return {
        "id": job.id,
        "company_name": job.company_name,
        "title": job.title,
        "location": job.location,
        "location_type": job.location_type,
        "apply_url": job.apply_url,
        "company_url": job.company_url,
        "ats": job.ats,
    }


def search_jobs(
    db: Session,
    *,
    keyword: str | None = None,
    company_name: str | None = None,
    location: str | None = None,
    location_type: str | None = None,
    ats: str | None = None,
    page: int = 1,
    limit: int = 20,
    sort: str = "newest",
) -> dict[str, object]:
    repository = JobRepository(db)
    jobs, total = repository.search_jobs(
        keyword=keyword,
        company_name=company_name,
        location=location,
        location_type=location_type,
        ats=ats,
        page=page,
        limit=limit,
        sort=sort,
    )
    return {
        "page": page,
        "limit": limit,
        "total": total,
        "jobs": [serialize_job(job) for job in jobs],
    }

