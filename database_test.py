import psycopg2

connection = psycopg2.connect(
    host="localhost",
    database="practice_db",
    user="postgres",
    password="C@rmelita1"
)

cursor = connection.cursor()

cursor.execute("""
INSERT INTO stream_sessions
(game_name, stream_length_hours, viewer_count)
VALUES
('Apex Legends', 3, 15)
""")

connection.commit()

print("New stream session added!")

cursor.close()
connection.close()