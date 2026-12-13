from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.database import get_db
from dependencies.auth_dependency import get_owned_project
from models.project import Project
from services.project_workflow import run_project

router = APIRouter()


@router.post("/run/{project_id}")
def run_complete_workflow(
    project: Project = Depends(get_owned_project),
    db: Session = Depends(get_db),
):
    return {"message": "Workflow completed", **run_project(db, project)}
