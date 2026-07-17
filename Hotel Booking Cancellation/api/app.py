from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi import HTTPException
from sqlmodel import SQLModel, Field, create_engine, Session
import pandas as pd
import joblib
import uuid

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

pipeline = joblib.load("/Users/client/Hotel Booking Cancellation/models/random_forest.pkl")

postgres_url = "postgresql://postgres:2002@localhost:5434/hotels_reservations"
engine = create_engine(postgres_url)

SEGMENT_MAP = {
    "Aviation": 0,
    "Complementary": 1,
    "Corporate": 2,
    "Offline": 3,
    "Online": 4,
}

class Reservation(SQLModel, table=True):
    booking_id: str = Field(default_factory=lambda: str(uuid.uuid4())[:8], alias="Booking_ID", primary_key=True)
    number_of_adults: int = Field(alias="number of adults")
    number_of_children: int = Field(alias="number of children")
    number_of_weekend_nights: int = Field(alias="number of weekend nights")
    number_of_week_nights: int = Field(alias="number of week nights")
    car_parking_space: int = Field(alias="car parking space")
    lead_time: int = Field(alias="lead time")
    market_segment_type: int = Field(alias="market segment type")
    average_price: float = Field(alias="average price")
    special_requests: int = Field(alias="special requests")
    type_of_meal: str = Field(default="Meal Plan 1")
    room_type: str = Field(default="Room_Type 1")
    repeated: int = Field(default=0)
    p_c: int = Field(default=0, alias="P-C")
    p_not_c: int = Field(default=0, alias="P-not-C")
    date_of_reservation: str = Field(default="")
    total_nights: int = Field(default=0)
    prediction_statut: str | None = Field(default=None)

    model_config = {"populate_by_name": True}


class ReservationInput(SQLModel):
    number_of_adults: int
    number_of_children: int
    number_of_weekend_nights: int
    number_of_week_nights: int
    car_parking_space: int = 0
    lead_time: int
    market_segment_type: str
    average_price: float
    special_requests: int = 0


@app.get("/")
def home():
    return {"message": "bienvenue sur l api de prediction de l annulation de reservation d hotel"}


@app.post("/prediction")
async def create_reser(reservation: ReservationInput):
    segment_code = SEGMENT_MAP.get(reservation.market_segment_type)
    if segment_code is None:
        raise HTTPException(status_code=400, detail=f"Segment invalide: {reservation.market_segment_type}")

    data = pd.DataFrame([{
        "number of adults": reservation.number_of_adults,
        "number of children": reservation.number_of_children,
        "number of weekend nights": reservation.number_of_weekend_nights,
        "number of week nights": reservation.number_of_week_nights,
        "car parking space": reservation.car_parking_space,
        "lead time": reservation.lead_time,
        "market segment type": segment_code,
        "average price": reservation.average_price,
        "special requests": reservation.special_requests,
    }])

    try:
        prediction = pipeline.predict(data)
        statut_predit = str(prediction[0])

        db_reservation = Reservation(
            number_of_adults=reservation.number_of_adults,
            number_of_children=reservation.number_of_children,
            number_of_weekend_nights=reservation.number_of_weekend_nights,
            number_of_week_nights=reservation.number_of_week_nights,
            car_parking_space=reservation.car_parking_space,
            lead_time=reservation.lead_time,
            market_segment_type=segment_code,
            average_price=reservation.average_price,
            special_requests=reservation.special_requests,
            prediction_statut=statut_predit,
        )

        with Session(engine) as session:
            session.add(db_reservation)
            session.commit()
            session.refresh(db_reservation)

        return {
            "prediction_statut": statut_predit,
            "statut_enregistrement": "Sauvegardé en base de données",
            "donnees_recues_et_traitees": data.to_dict(orient="records")[0],
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail="Erreur lors de la prédiction. Veuillez réessayer.")


@app.on_event("startup")
def create_startup():
    SQLModel.metadata.create_all(engine)