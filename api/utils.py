from schemas import PostSchema
from database_handler import post_table, database

async def post(payload: PostSchema):
    query = post_table.insert().values(title=payload.title, content=payload.content)
    return await database.execute(query)

async def get_post(post_id: int):
    query = post_table.select().where(post_table.c.id == post_id)

    return await database.fetch_one(query)

async def get_posts():
    query = post_table.select()
    return await database.fetch_all(query)

async def put(post_id: int, payload: PostSchema):
    query = post_table.update().where(post_table.c.id == post_id).values(title=payload.title, content=payload.content)
    await database.execute(query)
    return post_id


async def delete(post_id: int):
    query = post_table.delete().where(post_table.c.id == post_id)
    await database.execute(query)
    return post_id
