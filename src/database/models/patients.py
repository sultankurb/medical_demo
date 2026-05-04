from __future__ import annotations
from typing import TYPE_CHECKING, List

from sqlalchemy import String

from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.database.models import BaseORM
if TYPE_CHECKING:
    from src.database.models.medical_records import MedicalRecordsORM


class PatientsORM(BaseORM):
    __tablename__ = "patients"
    first_name: Mapped[str] = mapped_column(String(length=512))
    last_name: Mapped[str] = mapped_column(String(length=512))
    blood_group: Mapped[str] = mapped_column(String(length=32))
    public_diagnosis: Mapped[str | None] = mapped_column(String(length=512), nullable=True)
    hospital: Mapped[str] = mapped_column(String(length=512))
    records: Mapped[List[MedicalRecordsORM]] = relationship(
        'MedicalRecordsORM',
        back_populates="patient",
        lazy='joined'
    )