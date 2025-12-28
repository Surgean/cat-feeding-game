-- Create a table to store cat feed counts
CREATE TABLE IF NOT EXISTS feeds (
    cat_name TEXT PRIMARY KEY,
    feed_count INTEGER DEFAULT 0
);

-- Optional: insert initial cats with 0 feeds
INSERT OR IGNORE INTO feeds (cat_name, feed_count) VALUES ('Whiskers', 0);
INSERT OR IGNORE INTO feeds (cat_name, feed_count) VALUES ('Mittens', 0);
INSERT OR IGNORE INTO feeds (cat_name, feed_count) VALUES ('Shadow', 0);
INSERT OR IGNORE INTO feeds (cat_name, feed_count) VALUES ('Tiger', 0);
INSERT OR IGNORE INTO feeds (cat_name, feed_count) VALUES ('Luna', 0);
