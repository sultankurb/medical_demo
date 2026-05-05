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


import base64
import io
import uuid

import qrcode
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


@router.get("/qr-codes/{patient_pk}", name="patient_qr_code")
async def get_patient_qr_code(
    patient_pk: uuid.UUID,
    request: Request,
    session: AsyncSession = Depends(get_db_session),
):
    stmt = select(PatientsORM).where(PatientsORM.pk == patient_pk)
    result = await session.execute(stmt)
    patient = result.scalars().first()
    url = f"{settings.BASE_URL}/{patient_pk}"

    qr = qrcode.QRCode(version=1, box_size=10, border=4)
    qr.add_data(url)
    qr.make(fit=True)

    image = qr.make_image(fill_color="black", back_color="white")

    buffer = io.BytesIO()
    image.save(buffer, format="PNG")
    buffer.seek(0)

    qr_code_base64 = base64.b64encode(buffer.getvalue()).decode("utf-8")
    qr_code_data_uri = f"data:image/png;base64,{qr_code_base64}"

    return templates.TemplateResponse(
        request=request,
        name="qr-codes.html",
        context={
            "patient": patient,
            "patient_pk": patient_pk,
            "qr_code": qr_code_data_uri,
        },
    )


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
    stmt = select(PatientsORM)
    result = await session.execute(stmt)
    return templates.TemplateResponse(
        name="patients.html",
        context={"patients": result.scalars().unique()},
        request=request
    )