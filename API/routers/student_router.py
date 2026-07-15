from typing import Any
import uuid

from fastapi import APIRouter, Depends, HTTPException, status

from API.schemas.student_model import (
    branches,
    delete_response,
    get_response,
    patch_request,
    patch_response,
    post_request,
    post_response,
    put_request,
    put_response,
)

from dependency.student_Dep import ServiceDep
from dependency.admin_Dep  import require_role

router=APIRouter(prefix="/student", tags=["student"])

@router.get("/",response_model=get_response)
async def return_details(id: uuid.UUID, service: ServiceDep):
    details = await service.get(id)
    if details is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Wrong id"
        )
    return details

@router.get("/{branch}")
async def return_occurrence(branch: branches, name: str, service: ServiceDep) -> dict[str, Any]:
    occurence = await service.get_occurence(branch, name)
    if occurence is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No such student exists"
        )
    return occurence

@router.patch("/{id}",response_model=patch_response)
async def update_student(
    id: uuid.UUID,
    data: patch_request,
    service: ServiceDep
    ):
    res = await service.update_student(id,data)
    if not res:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="no such student or empty feilds")
    return res

@router.post("/",response_model=post_response)
async def add_student(                    
    data: post_request,
    service: ServiceDep,
    admin =Depends(require_role("admin"))    # Body
):
    res = await service.add_student(data,admin)
    return res
    
    

@router.put("/{id}",response_model=put_response)
async def replace_student(
    id: uuid.UUID,                    # Path Parameter
    data: put_request,
    service: ServiceDep     # Body
):
    res = await service.replace(id,data)
    if not res:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="no such student or empty feilds")
    return res
   
@router.delete("/{id}",response_model=delete_response)
async def delete_student(
    id: uuid.UUID,
    service: ServiceDep
):
    res = await service.delete(id)
    if not res:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="no such student or empty feilds")
    return res
    







