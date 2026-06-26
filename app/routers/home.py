from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.portfolio_models import Hero, Role, Stat
from app.schemas.schemas import HomePageResponse

router = APIRouter()


@router.get("/", response_model=HomePageResponse)
def get_home_content(db: Session = Depends(get_db)):
    """
    Returns all content needed to render the Angular HomeComponent:
      - hero section (tag, name, description)
      - roles list (for the rotating role text)
      - stats list (the metrics below the description)
    """
    hero = db.query(Hero).first()
    if not hero:
        raise HTTPException(status_code=404, detail="Hero content not found")

    roles = (
        db.query(Role)
        .filter(Role.is_active == True)
        .order_by(Role.order)
        .all()
    )
    if not roles:
        raise HTTPException(status_code=404, detail="No roles found")

    stats = (
        db.query(Stat)
        .order_by(Stat.order)
        .all()
    )
    if not stats:
        raise HTTPException(status_code=404, detail="No stats found")

    return HomePageResponse(hero=hero, roles=roles, stats=stats)
