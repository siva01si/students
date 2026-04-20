import psycopg2

# Hardcoded connection string (TEMPORARY for local testing only)
DB_URL = "host=mydbser.postgres.database.azure.com port=5432 dbname=votingdb user=azureuser@mydbser password=Welcome@0103 sslmode=require"


def get_connection():
    return psycopg2.connect(DB_URL)


def init_db():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS votes (
        id SERIAL PRIMARY KEY,
        vote_type VARCHAR(10)
    )
    """)

    conn.commit()
    cur.close()
    conn.close()


def add_vote(vote_type):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("INSERT INTO votes (vote_type) VALUES (%s)", (vote_type,))

    conn.commit()
    cur.close()
    conn.close()


def get_results():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT vote_type, COUNT(*) 
        FROM votes 
        GROUP BY vote_type
    """)

    rows = cur.fetchall()

    result = {"robot": 0, "human": 0}

    for row in rows:
        result[row[0]] = row[1]

    cur.close()
    conn.close()

    return result