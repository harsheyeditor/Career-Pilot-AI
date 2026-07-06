"""CareerPilot AI -- Project Repository"""

from typing import Optional
from sqlalchemy.orm import Session
from app.models.project import Project


class ProjectRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_by_profile(self, profile_id: int) -> list[Project]:
        return self.db.query(Project).filter(Project.profile_id == profile_id).all()

    def get_by_id(self, project_id: int) -> Optional[Project]:
        return self.db.query(Project).filter(Project.id == project_id).first()

    def create(self, profile_id: int, **kwargs) -> Project:
        project = Project(profile_id=profile_id, **kwargs)
        self.db.add(project)
        self.db.commit()
        self.db.refresh(project)
        return project

    def delete(self, project: Project) -> None:
        self.db.delete(project)
        self.db.commit()

    def delete_all_by_profile(self, profile_id: int) -> None:
        self.db.query(Project).filter(Project.profile_id == profile_id).delete()
        self.db.commit()
