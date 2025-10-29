from fastapi import FastAPI, Response
from faststream.redis.fastapi import RedisRouter

from portal.models import Product
from portal.settings import Settings

router = RedisRouter(Settings().REDIS_URL)
app = FastAPI()

app.include_router(router)
    

@router.post('/buy/')
async def buy(product: Product, user: ...):
    in_stock = await router.broker.publish(product, 'storage', rpc=True)
    may_pay = await router.broker.publish(user, 'pay', rpc=True)
    
    if in_stock:
        if may_pay:
            return Response('Compra efetuada com sucesso !!!', status_code=200)