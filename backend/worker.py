from redis import Redis
from rq import Queue, Worker

from .app.config import get_settings


import utils.transport
import utils.session
def main() -> None:
    connection = Redis.from_url(get_settings().redis_url)
    Worker([Queue("documents", connection=connection)], connection=connection).work()


if __name__ == "__main__":
    main()
