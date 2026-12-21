from contextlib import asynccontextmanager
from typing import Annotated
from fastapi import FastAPI, HTTPException, Path
from prometheus_fastapi_instrumentator import Instrumentator
from .database import get_conn, init_db, run_with_schema
from .models import ItemIn, ItemOut

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(title="DevOps Demo API", lifespan=lifespan)
Instrumentator().instrument(app).expose(app)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/items", response_model=list[ItemOut])
def list_items():
    def query():
        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT id, name FROM items ORDER BY id;")
                return cur.fetchall()
    rows = run_with_schema(query)
    return [{"id": r[0], "name": r[1]} for r in rows]

@app.post("/items", response_model=ItemOut, status_code=201)
def create_item(item: ItemIn):
    def insert():
        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO items (name) VALUES (%s) RETURNING id, name;",
                    (item.name,),
                )
                row = cur.fetchone()
            conn.commit()
        return row
    row = run_with_schema(insert)
    return {"id": row[0], "name": row[1]}

@app.get("/items/{item_id}", response_model=ItemOut)
def get_item(item_id: Annotated[int, Path(ge=1, le=2147483647)]):
    def query():
        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "SELECT id, name FROM items WHERE id = %s;",
                    (item_id,),
                )
                return cur.fetchone()
    row = run_with_schema(query)
    if row is None:
        raise HTTPException(status_code=404, detail="Item no encontrado")
    return {"id": row[0], "name": row[1]}

@app.get("/version")
def version():
    return {"version": "v2"}
