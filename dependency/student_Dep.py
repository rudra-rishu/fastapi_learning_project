from typing import Annotated

from fastapi import Depends

from API.serviceLayer.student_service import StudentService
from dependency.connection import sessionDep
from database.Student_repo.student_repo import StudentRepository

def get_student_repo(session:sessionDep)->StudentRepository:
    return StudentRepository(session)

repoDep=Annotated[StudentRepository,Depends(get_student_repo)]


def get_student_service(repo:repoDep)-> StudentService:
    return  StudentService(repo)


ServiceDep = Annotated[StudentService, Depends(get_student_service)]