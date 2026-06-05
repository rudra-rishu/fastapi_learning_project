import sqlite3
from typing import Any
from .schemas import post_request, put_request, patch_request

class database:
    def __init__(self):
        self.conn = sqlite3.connect('mydatabase.db',check_same_thread=False)
        self.cur = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cur.execute("""
            CREATE TABLE if not exists students (
                id INTEGER PRIMARY KEY,
                name TEXT ,
                branch TEXT ,
                year INTEGER ,
                age integer
                )
            """)
        
    def get(self,id:int)->dict[str,Any] | None:
        self.cur.execute("""
                select * from students where id=:id
        """,
        {
            "id":id
        }                         
        )
        
        row_tuple=self.cur.fetchone()
        if row_tuple is None:
            return None
        row_dict={}
        column_names=[i[0] for i in self.cur.description]
        for k,v in zip(column_names,row_tuple):
            row_dict[k]=v
                
        return{
            **row_dict
        }
    def post(self,data:post_request)->tuple[bool, Any]:
        self.cur.execute("select max(id) from students")
        x=self.cur.fetchone()
        if x[0] is None:
            new_id = 1
        else:
            new_id = x[0] + 1
        self.cur.execute("insert into students values(:id,:name,:branch,:year,:age)",
                         {
                            "id":new_id,
                             **data.model_dump()
                         }
                         )
        self.conn.commit()
        return (True,new_id) if self.cur.rowcount == 1 else (False,0)
    
    def put(self,id:int,data:put_request)->bool:
        self.cur.execute("update students set name=:name ,year=:year,age=:age where id=:id",{
            **data.model_dump(),
            "id":id
        })
        if self.cur.rowcount == 0:
            return False
        self.conn.commit()
        return True
    
    

    def patch(self,id:int,data:patch_request)->bool:
        
        update_data = data.model_dump(exclude_unset=True)
        if update_data!={}:
            set_clause = ", ".join(
                f"{column} = :{column}"
                for column in update_data
            )
            query=f"update students set {set_clause} where id=:id"

            self.cur.execute(query, {
                **update_data,
                "id":id
            })

        if self.cur.rowcount == 0:
            return False
        self.conn.commit()
        return True
    
    def delete(self,id:int)->bool:
        self.cur.execute("delete  from students where id=?",(id,))
        if self.cur.rowcount == 0:
            return False
        self.conn.commit()
        return True
    

    def dump(self)->dict[str,Any]:
        self.cur.execute("select * from students")
        rows=self.cur.fetchall()
        db={}
        for i in rows:
            db[i[0]]={
                "name":i[1],
                "branch":i[2],
                "year":i[3],
                "age":i[4]
            }

        return db
        
       
db = database()








        

        
    
        
        









