# Creates a messages table
from core.database import DatabaseManager

database_manager = DatabaseManager()

cur = database_manager.db.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS messages (
    id SERIAL PRIMARY KEY,
    user_id INTEGER,
    user_name TEXT,
    message TEXT,
    is_edited BOOLEAN,
    date TIMESTAMPTZ,
    edit_date TIMESTAMPTZ,
    channel_id INTEGER,
    channel_name TEXT,
    guild_id INTEGER,
    guild_name TEXT,
    category_id INTEGER,
    category_name TEXT,
    is_bot BOOLEAN DEFAULT false,
    discord_id INTEGER UNIQUE
);
""")
