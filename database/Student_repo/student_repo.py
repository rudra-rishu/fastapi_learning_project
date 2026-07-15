from sqlalchemy import select, func
from database.models.DBmodels import students

class StudentRepository:
    def __init__(self, session):
        self.session = session

    async def get_by_id(self, student_id: int):
        return await self.session.get(students, student_id)

    async def count_by_branch_and_name(self, branch: str, name: str) -> int:
        # DB does the heavy lifting now, rather than Python looping over all rows
        query = select(func.count(students.id)).where(
            students.branch == branch,
            students.name == name
        )
        return await self.session.scalar(query)

    async def add(self, student_obj: students) -> students:
        self.session.add(student_obj)
        await self.session.commit()
        await self.session.refresh(student_obj)
        return student_obj

    async def update(self, student_obj: students, data_dict: dict) -> students:
        student_obj.sqlmodel_update(data_dict)
        await self.session.commit()
        return student_obj

    async def delete(self, student_obj: students):
        await self.session.delete(student_obj)
        await self.session.commit()

    