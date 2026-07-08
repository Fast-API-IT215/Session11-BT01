from sqlalchemy.orm import Session
from fastapi import HTTPException

from model import ParkingSlotModel, ParkingSlotRequestDTO


def create_slot(db: Session, slot: ParkingSlotRequestDTO):

    try:

        check = db.query(ParkingSlotModel).filter(
            ParkingSlotModel.slot_code == slot.slot_code
        ).first()

        if check:
            raise HTTPException(
                status_code=400,
                detail="Slot code already exists"
            )

        new_slot = ParkingSlotModel(
            slot_code=slot.slot_code,
            zone_name=slot.zone_name,
            max_weight=slot.max_weight
        )

        db.add(new_slot)

        db.commit()

        db.refresh(new_slot)

        return new_slot

    except HTTPException:
        raise

    except Exception:

        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Internal Server Error"
        )


def get_all_slots(db: Session):

    return db.query(ParkingSlotModel).all()


def get_slot_by_id(db: Session, slot_id: int):

    slot = db.query(ParkingSlotModel).filter(
        ParkingSlotModel.id == slot_id
    ).first()

    if slot is None:

        raise HTTPException(
            status_code=404,
            detail="Parking slot not found"
        )

    return slot