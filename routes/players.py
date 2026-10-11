from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

import models
from database import get_db
from schemas import PlayerCreate, PlayerEdit
from security import get_current_user

router = APIRouter(prefix="/players", tags=["Players"])


@router.get("")
def get_players(db: Session = Depends(get_db)):
    return db.query(models.Player).all()


@router.get("/leaderboard")
def get_leaderboard(db: Session = Depends(get_db)):
    players = db.query(models.Player).all()

    players.sort(
        key=lambda player: player.scores[-1].score if player.scores else 0, reverse=True
    )

    return players


@router.get("/{id}")
def get_player(id: int, db: Session = Depends(get_db)):
    player = db.query(models.Player).filter(models.Player.id == id).first()

    if player is None:
        raise HTTPException(status_code=404, detail="Player not found")

    return player


@router.post("/add")
def create_player(
    player_data: PlayerCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    new_player = models.Player(username=player_data.username, user_id=current_user.id)

    db.add(new_player)
    db.commit()
    db.refresh(new_player)

    return new_player


@router.patch("/edit/{id}")
def edit_player(
    id: int,
    edited_player: PlayerEdit,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    player = db.query(models.Player).filter(models.Player.id == id).first()

    if player is None:
        raise HTTPException(status_code=404, detail="Player not found")

    if player.user_id != current_user.id:
        raise HTTPException(
            status_code=403, detail="You cannot edit another user's player"
        )

    player.username = edited_player.username

    db.commit()
    db.refresh(player)

    return player


@router.delete("/{id}")
def delete_player(
    id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    player = db.query(models.Player).filter(models.Player.id == id).first()

    if player is None:
        raise HTTPException(status_code=404, detail="Player not found")

    if player.user_id != current_user.id:
        raise HTTPException(
            status_code=403, detail="You cannot delete another user's player"
        )

    db.delete(player)
    db.commit()

    return f"Player with id {id} deleted"
