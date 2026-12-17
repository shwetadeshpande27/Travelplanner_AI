from sqlalchemy import create_engine, text


# =========================================================
# MYSQL DATABASE CONFIGURATION
# =========================================================

DATABASE_URL = (
    "mysql+pymysql://root:your_password@localhost:3306/smart_travel_db"
)


engine = create_engine(
    DATABASE_URL,
    echo=False,
    pool_pre_ping=True
)


# =========================================================
# CREATE TRIPS TABLE
# =========================================================

def create_table():

    with engine.connect() as connection:

        connection.execute(
            text(
                """
                CREATE TABLE IF NOT EXISTS trips (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    destination VARCHAR(255) NOT NULL,
                    days INT NOT NULL,
                    people INT NOT NULL,
                    budget FLOAT NOT NULL,
                    interests TEXT,
                    itinerary LONGTEXT NOT NULL
                )
                """
            )
        )

        connection.commit()


# =========================================================
# SAVE TRIP
# =========================================================

def save_trip(
    destination,
    days,
    people,
    budget,
    interests,
    itinerary
):

    with engine.connect() as connection:

        result = connection.execute(
            text(
                """
                INSERT INTO trips
                (
                    destination,
                    days,
                    people,
                    budget,
                    interests,
                    itinerary
                )
                VALUES
                (
                    :destination,
                    :days,
                    :people,
                    :budget,
                    :interests,
                    :itinerary
                )
                """
            ),
            {
                "destination": destination,
                "days": days,
                "people": people,
                "budget": budget,
                "interests": interests,
                "itinerary": itinerary
            }
        )

        connection.commit()

        return result.lastrowid


# =========================================================
# GET ALL SAVED TRIPS
# =========================================================

def get_all_trips():

    with engine.connect() as connection:

        result = connection.execute(
            text(
                """
                SELECT *
                FROM trips
                ORDER BY id DESC
                """
            )
        )

        return result.mappings().all()


# =========================================================
# GET ONE TRIP
# =========================================================

def get_trip(trip_id):

    with engine.connect() as connection:

        result = connection.execute(
            text(
                """
                SELECT *
                FROM trips
                WHERE id = :trip_id
                """
            ),
            {
                "trip_id": trip_id
            }
        )

        return result.mappings().first()
