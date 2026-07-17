PRAGMA foreign_keys=ON;
CREATE TABLE IF NOT EXISTS investors(
 id INTEGER PRIMARY KEY,
 name TEXT NOT NULL,
 platform TEXT NOT NULL,
 username TEXT NOT NULL,
 enabled INTEGER DEFAULT 1,
 created_at TEXT DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS posts(
 id INTEGER PRIMARY KEY AUTOINCREMENT,
 investor_id INTEGER NOT NULL,
 platform_post_id TEXT NOT NULL,
 posted_at TEXT,
 downloaded_at TEXT,
 text TEXT,
 url TEXT,
 language TEXT,
 likes INTEGER DEFAULT 0,
 reposts INTEGER DEFAULT 0,
 replies INTEGER DEFAULT 0,
 views INTEGER DEFAULT 0,
 hash TEXT,
 deleted INTEGER DEFAULT 0,
 last_seen TEXT,
 FOREIGN KEY(investor_id) REFERENCES investors(id)
);
CREATE INDEX IF NOT EXISTS idx_post ON posts(platform_post_id);
CREATE INDEX IF NOT EXISTS idx_deleted ON posts(deleted);
CREATE INDEX IF NOT EXISTS idx_posted ON posts(posted_at);
CREATE INDEX IF NOT EXISTS idx_last_seen ON posts(last_seen);
CREATE TABLE IF NOT EXISTS post_history(
 id INTEGER PRIMARY KEY AUTOINCREMENT,
 post_id INTEGER,
 change_date TEXT,
 field_name TEXT,
 old_value TEXT,
 new_value TEXT,
 FOREIGN KEY(post_id) REFERENCES posts(id)
);
