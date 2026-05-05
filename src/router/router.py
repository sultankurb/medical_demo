import uuid

from fastapi import APIRouter, Depends, Request
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from src.config.config import settings
from src.database.models.patients import PatientsORM
from src.templates import templates


router = APIRouter(prefix="", tags=["patients"])

engine = create_async_engine(settings.DB_URL)
async_session = async_sessionmaker(engine, expire_on_commit=False)


async def get_db_session():
    async with async_session() as session:
        yield session


@router.get("/{patient_pk}", name="patient_detail")
async def get_patient_by_pk(
    patient_pk: uuid.UUID,
    request: Request,
    session: AsyncSession = Depends(get_db_session),
):
    stmt = select(PatientsORM).where(PatientsORM.pk == patient_pk)
    result = await session.execute(stmt)
    return templates.TemplateResponse(
        request=request,
        name="patient.html",
        context={"patients": [result.scalars().first()]}
    )


@router.get("/", name="patients_list")
async def get_patients(request: Request, session: AsyncSession = Depends(get_db_session)):
    stmt = select(PatientsORM).filter_by(last_name=PatientsORM.last_name)
    result = await session.execute(stmt)
    return templates.TemplateResponse(
        name="patients.html",
        context={"patients": result.scalars().unique()},
        request=request
    )
