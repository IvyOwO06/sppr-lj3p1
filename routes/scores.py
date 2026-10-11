from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

import models
from database import get_db
from schemas import Score
from security import get_current_user

router = APIRouter(tags=["Scores"])


@router.post("/players/{id}/scores")
def add_score(
    id: int,
    score_data: Score,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    player = db.query(models.Player).filter(models.Player.id == id).first()

    if player is None:
        raise HTTPException(status_code=404, detail="Player not found")

    if player.user_id != current_user.id:
        raise HTTPException(
            status_code=403, detail="You cannot add scores to another user's player"
        )

    new_score = models.Score(score=score_data.score, player_id=id)

    db.add(new_score)
    db.commit()
    db.refresh(new_score)

    return new_score


@router.get("/players/{id}/scores")
def get_scores(
    id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    player = db.query(models.Player).filter(models.Player.id == id).first()

    if player is None:
        raise HTTPException(status_code=404, detail="Player not found")

    if player.user_id != current_user.id:
        raise HTTPException(
            status_code=403, detail="You cannot view another user's scores"
        )

    return player.scores


@router.delete("/scores/{id}")
def delete_score(
    id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    score = db.query(models.Score).filter(models.Score.id == id).first()

    if score is None:
        raise HTTPException(status_code=404, detail="Score not found")

    if score.player.user_id != current_user.id:
        raise HTTPException(
            status_code=403, detail="You cannot delete another user's score"
        )

    db.delete(score)
    db.commit()

    return f"Score with id {id} deleted"
