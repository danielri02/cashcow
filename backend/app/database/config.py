import os

from dotenv import load_dotenv
load_dotenv()

DB_NAME = "cashcow"
# PG_URL = os.environ.get(
#     "PG_URL",
#     "postgresql+asyncpg://postgres:postgres@localhost:5432",
# )
PG_URL = "postgresql+asyncpg://postgres:postgres@localhost:5432"

DB_URL = f"{PG_URL}/{DB_NAME}"

print(DB_URL)
