from datetime import datetime, timezone

from fastapi import APIRouter, HTTPException

from api.schemas import PostCreate, PostDB
from database_handler import database, posts

router = APIRouter()


@router.post("/", response_model=PostDB, status_code=201)
async def create_post(post: PostCreate):
    created_at = datetime.now(timezone.utc)
    query = posts.insert().values(
        title=post.title,
        content=post.content,
        created_at=created_at,
    )
    post_id = await database.execute(query)
    return {**post.model_dump(), "id": post_id, "created_at": created_at}


@router.get("/", response_model=list[PostDB])
async def list_posts():
    query = posts.select().order_by(posts.c.created_at.desc())
    return await database.fetch_all(query)


@router.get("/{post_id}", response_model=PostDB)
async def get_post(post_id: int):
    query = posts.select().where(posts.c.id == post_id)
    post = await database.fetch_one(query)

    if post is None:
        raise HTTPException(status_code=404, detail="Post not found")

    return post
