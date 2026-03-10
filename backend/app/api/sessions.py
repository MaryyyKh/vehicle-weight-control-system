from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.services.anpr_stub import fake_recognize_plate
from app.services.weight_logic import start_session, finish_session


router = APIRouter(prefix="/sessions")


@router.post("/enter")
def vehicle_enter(weight: float, db: Session = Depends(get_db)):
    plate = fake_recognize_plate()
    session = start_session(db, plate, weight)
    return {"plate": plate, "session_id": session.id}


@router.post("/exit")
def vehicle_exit(plate: str, weight: float, db: Session = Depends(get_db)):
    session = finish_session(db, plate, weight)
    if not session:
        return {"error": "Session not found"}
    return {"status": "completed", "cargo_weight": session.cargo_weight}
