


from database.Student_repo.student_repo import StudentRepository
from database.models.DBmodels import students
import uuid

class StudentService:
    def __init__(self, repo: StudentRepository):
        self.repo = repo

    async def get(self, student_id: int):
        return await self.repo.get_by_id(student_id)

    async def get_occurence(self, branch: str, name: str):
        count = await self.repo.count_by_branch_and_name(branch, name)
        
        if count == 0:
            return None

        # Business logic: formatting the specific dictionary required by the API
        return {
            "name": name,
            "branch": branch,
            "count": count,
        }

    async def add_student(self, data,admin):
        # Convert Pydantic/API model to DB model
        student_obj = students(**data.model_dump(),added_by=uuid.UUID(admin.get("sub")))
        try:
            added_student = await self.repo.add(student_obj)
            return {"status": "added", "id": added_student.id}
        except Exception as e:
            print(f"database error: {e}")
            return {"status": "not added"}

    async def update_student(self, student_id: int, data):
        # 1. Fetch
        student_obj = await self.repo.get_by_id(student_id)
        if not student_obj:
            return None
            
        # 2. Update via repo
        try:
            update_data = data.model_dump(exclude_none=True)
            updated_student = await self.repo.update(student_obj, update_data)
            return {"status": "updated", "id": updated_student.id}
        except Exception:
            return {"status": "not updated"}

    async def replace(self,id:int,data):
        student_obj = await self.repo.get_by_id(id)
        if not student_obj:
            return None
            
        # 2. Update via repo
        try:
            update_data = data.model_dump()
            updated_student = await self.repo.update(student_obj, update_data)
            return {"status": "updated", "id": updated_student.id}
        except Exception:
            return {"status": "not updated"}





    async def delete(self, student_id: int):
        student_obj = await self.repo.get_by_id(student_id)
        if not student_obj:
            return None
            
        try:
            await self.repo.delete(student_obj)
            return {"status": "deleted"}
        except Exception:
            return {"status": "not deleted"}