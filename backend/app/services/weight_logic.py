from datetime import datetime
from sqlalchemy.orm import Session
from app.models.vehicle import Vehicle
from app.models.weight_session import WeightSession


def start_session(db: Session, plate: str, weight: float):
    vehicle = db.query(Vehicle).filter_by(license_plate=plate).first()
    if not vehicle:
        vehicle = Vehicle(license_plate=plate)
        db.add(vehicle)
        db.commit()
        db.refresh(vehicle)

    session = WeightSession(
        vehicle_id=vehicle.id,
        datetime_in=datetime.utcnow(),
        weight_in=weight,
        status="IN_PROGRESS"
    )
    db.add(session)
    db.commit()
    return session


def finish_session(db: Session, plate: str, weight: float):
    session = (
        db.query(WeightSession)
        .join(Vehicle)
        .filter(Vehicle.license_plate == plate)
        .filter(WeightSession.status == "IN_PROGRESS")
        .first()
    )

    if not session:
        return None

    session.datetime_out = datetime.utcnow()
    session.weight_out = weight
    session.cargo_weight = weight - session.weight_in
    session.status = "COMPLETED"

    db.commit()
    return session
