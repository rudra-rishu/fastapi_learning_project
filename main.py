

from contextlib import asynccontextmanager

from fastapi import FastAPI

from scalar_fastapi import get_scalar_api_reference

from API.master_router import master_router
from database.DBinteraction import create_table ,init_redis,close_redis



@asynccontextmanager
async def lifespan_handler(app:FastAPI):
    await create_table()
    await init_redis()
    yield
    await close_redis()
    

app = FastAPI(lifespan=lifespan_handler,)
app.include_router(master_router)



 


   
@app.get("/scalar",include_in_schema=False)
def get_docs():
    return get_scalar_api_reference(openapi_url=app.openapi_url,title="scalar_API",)




