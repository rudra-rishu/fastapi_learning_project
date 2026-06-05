from typing import Any
from fastapi import FastAPI, HTTPException, status
from .schemas import (
    get_response,
    branches,
    patch_response,
    patch_request,
    post_response,
    post_request,
    put_request,
    delete_response,
    put_response
)

from .SQLdatabase import database
from scalar_fastapi import get_scalar_api_reference
app = FastAPI()

db=database()

@app.get("/students",response_model=get_response)
def return_details(id: int) :
    row=db.get(id)
    if row is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Wrong id"
        )

    return row


@app.get("/students/branch/{branch}")
def return_occurrence(branch: branches, name: str) ->dict[str,Any] :
    c = 0
    rows =db.dump()
    for student in rows.values():
        if student["name"] == name and student["branch"] == branch:
            c += 1

    if c == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No such student exists"
        )

    return {
        "name": name,
        "branch": branch,
        "count": c
    }

@app.patch("/students/{id}",response_model=patch_response)
def update_student(
    id: int,
    data:patch_request
    )  :
    x=db.patch(id,data)
    if x is True:
        return {"status": "added","id":id}
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="no such student or empty feilds")

@app.post("/students/",response_model=post_response)
def add_student(                    
    data:post_request       # Body
):
    x=db.post(data)
    if x[0] is True:
        return {
            
            "status":"added",
            "id":x[1]
            
            
        }
    else:
        return{
        "status":"not added"
    }


@app.put("/students/{id}",response_model=put_response)
def replace_student(
    id: int,                    # Path Parameter
    data: put_request       # Body
):
    x=db.put(id,data)
    if x is True:
        return {            
            "status":"added",
            "id":id  
        }
    else:
        return{
        "status":"not added"
    }
   
@app.delete("/students/{id}",response_model=delete_response)
def delete_student(
    id: int
):
    x=db.delete(id)

    if x is True:
        return {
        "status":"deleted"
    }
    else:
        return{
            "status":"not deleted"
        }




   
@app.get("/scalar",include_in_schema=False)
def get_docs():
    return get_scalar_api_reference(openapi_url=app.openapi_url,title="scalar_API",)



