import logging
from telethon import TelegramClient
from os import getenv
from RAUSHAN.data import ALTRON

logging.basicConfig(format='[%(levelname) 5s/%(asctime)s] %(name)s: %(message)s', level=logging.WARNING)

API_ID = "21803165"
API_HASH = "05e5e695feb30e25bef47484cc006da7"
CMD_HNDLR = getenv("CMD_HNDLR", default=".")
HEROKU_APP_NAME = getenv("HEROKU_APP_NAME", None)
HEROKU_API_KEY = getenv("HEROKU_API_KEY", "cb2147ff-d743-49fc-a18e-6a40aec75e77")

TOKENS = [
    getenv("BOT_TOKEN", default=None),
    getenv("BOT_TOKEN2", default=None),
    getenv("BOT_TOKEN3", default=None),
    getenv("BOT_TOKEN4", default=None),
    getenv("BOT_TOKEN5", default=None),
    getenv("BOT_TOKEN6", default=None),
    getenv("BOT_TOKEN7", default=None),
    getenv("BOT_TOKEN8", default=None),
    getenv("BOT_TOKEN9", default=None),
    getenv("BOT_TOKEN10", default=None),
]

# 0 = BOT_TOKEN, 1 = BOT_TOKEN2 ... 9 = BOT_TOKEN10
ACTIVE_BOT = int(getenv("ACTIVE_BOT", default="0"))
BOT_TOKEN = TOKENS[ACTIVE_BOT]

SUDO_USERS = list(map(lambda x: int(x), getenv("SUDO_USERS", default="7663073502").split()))
for x in ALTRON:
    SUDO_USERS.append(x)
OWNER_ID = int(getenv("OWNER_ID", default="7663073502"))
SUDO_USERS.append(OWNER_ID)


# 🔥 DUMMY CLIENT (jo kuch nahi karega, bas decorator error se bachayega)
class DummyClient:
    def on(self, *args, **kwargs):
        def decorator(func):
            return func
        return decorator
    async def run_until_disconnected(self):
        return
    def __getattr__(self, name):
        return lambda *a, **kw: None


# Asli client sirf 1
X1 = TelegramClient('X1', API_ID, API_HASH).start(bot_token=BOT_TOKEN)

# Baaki sab dummy (inka koi event trigger nahi hoga)
X2 = DummyClient()
X3 = DummyClient()
X4 = DummyClient()
X5 = DummyClient()
X6 = DummyClient()
X7 = DummyClient()
X8 = DummyClient()
X9 = DummyClient()
X10 = DummyClient()