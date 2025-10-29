from faststream.redis import RedisBroker
from faststream import FastStream

from storage.settings import Settings


broker = RedisBroker(Settings().REDIS_URL)
app = FastStream(broker)


products = [
    'Camiseta',
    'Bermuda',
    'PS5',
    'PC'
]


@broker.subscriber('storage')
async def storage(product: ...):
    if product.name in products:
        return True