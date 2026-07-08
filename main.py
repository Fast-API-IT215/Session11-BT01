from datetime import datetime, timezone, UTC

from fastapi import FastAPI, Depends, Request
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from model import ParkingSlotRequestDTO
from parking import *

Base.metadata.create_all(bind=engine)

app = FastAPI()


def response(statusCode, message, error, data, path):

    return {
        "statusCode": statusCode,
        "message": message,
        "error": error,
        "data": data,
        "path": path,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


@app.post("/parking-slots")
def create_parking_slot(
    request: Request,
    slot: ParkingSlotRequestDTO,
    db: Session = Depends(get_db)
):

    result = create_slot(db, slot)

    return response(
        201,
        "Thêm vị trí đỗ xe thành công",
        None,
        result,
        request.url.path
    )


@app.get("/parking-slots")
def get_all_parking_slots(
    request: Request,
    db: Session = Depends(get_db)
):

    result = get_all_slots(db)

    return response(
        200,
        "Lấy danh sách thành công",
        None,
        result,
        request.url.path
    )


@app.get("/parking-slots/{slot_id}")
def get_parking_slot(
    slot_id: int,
    request: Request,
    db: Session = Depends(get_db)
):

    result = get_slot_by_id(db, slot_id)

    return response(
        200,
        "Lấy chi tiết thành công",
        None,
        result,
        request.url.path
    )