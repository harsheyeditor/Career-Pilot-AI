"""CareerPilot AI -- Certification Repository"""

from typing import Optional
from sqlalchemy.orm import Session
from app.models.certification import Certification


class CertificationRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_by_profile(self, profile_id: int) -> list[Certification]:
        return self.db.query(Certification).filter(Certification.profile_id == profile_id).all()

    def get_by_id(self, cert_id: int) -> Optional[Certification]:
        return self.db.query(Certification).filter(Certification.id == cert_id).first()

    def create(self, profile_id: int, **kwargs) -> Certification:
        cert = Certification(profile_id=profile_id, **kwargs)
        self.db.add(cert)
        self.db.commit()
        self.db.refresh(cert)
        return cert

    def delete(self, cert: Certification) -> None:
        self.db.delete(cert)
        self.db.commit()

    def delete_all_by_profile(self, profile_id: int) -> None:
        self.db.query(Certification).filter(Certification.profile_id == profile_id).delete()
        self.db.commit()
