from __future__ import annotations
from typing import TYPE_CHECKING
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Text, ForeignKey

from src.database.models import BaseORM
import uuid
if TYPE_CHECKING:
    from src.database.models.patients import PatientsORM


class MedicalRecordsORM(BaseORM):
    __tablename__ = 'medical_records'
    description: Mapped[str] = mapped_column(Text())
    allergies: Mapped[str] = mapped_column(Text())
    patient_pk: Mapped[uuid.UUID] = mapped_column(
        ForeignKey(column='patients.pk', ondelete='CASCADE')
    )
    patient: Mapped[PatientsORM] = relationship(
        "PatientsORM",
        back_populates="records",
        lazy="joined",
    )
