def init_db(conn) -> None:
    with conn.cursor() as cursor:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL UNIQUE,
                hashed_password TEXT NOT NULL
            );
                       
            CREATE TABLE IF NOT EXISTS tasks (
                id TEXT PRIMARY KEY,
                user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                title TEXT NOT NULL,
                prioirty INTEGER NOT NULL CHECK (priority IN (1,2,3)),
                status TEXT NOT NULL
                );
                """
            )
        conn.commit()