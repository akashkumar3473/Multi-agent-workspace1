from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.database import get_db
from dependencies.auth_dependency import get_owned_project
from models.project import Project
from services.project_workflow import run_stage

router = APIRouter()


@router.post("/{project_id}")
def generate_code(
    project: Project = Depends(get_owned_project),
    db: Session = Depends(get_db),
):
    run_stage(db, project, "coding")
    return {"message": "Coding Agent completed successfully"}
