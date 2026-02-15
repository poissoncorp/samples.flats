from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from ravendb import DocumentStore, AbstractIndexCreationTask
from ravendb import CreateDatabaseOperation, GetDatabaseNamesOperation
from typing import List
import os

from ravendb.documents.indexes.spatial.configuration import SpatialUnits
from ravendb.serverwide.database_record import DatabaseRecord

from models import EVCharger, EVChargerResponse, SearchByRadiusRequest
from seed_data import SAMPLE_CHARGERS

# Initialize FastAPI app
app = FastAPI(title="France EV Charger Finder API")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# RavenDB configuration - using live test server
RAVENDB_URL = os.getenv("RAVENDB_URL", "http://live-test.ravendb.net")
DATABASE_NAME = "EVChargerDB"

# Initialize document store
store = DocumentStore(urls=[RAVENDB_URL], database=DATABASE_NAME)
store.initialize()


# Define spatial index for EV chargers
class EVChargers_SpatialIndex(AbstractIndexCreationTask):
    """Spatial index for EV charger locations."""
    def __init__(self):
        super().__init__()
        self.map = """
        from charger in docs.EVChargers
        select new {
            charger.name,
            charger.operator_name,
            location = this.CreateSpatialField(charger.location.latitude, charger.location.longitude)
        }
        """


def ensure_database_exists():
    """Create the database if it doesn't exist."""
    try:
        # Get list of existing databases
        get_db_names_op = GetDatabaseNamesOperation(0, 100)
        db_names = store.maintenance.server.send(get_db_names_op)

        if DATABASE_NAME not in db_names:
            print(f"Database '{DATABASE_NAME}' does not exist. Creating...")
            # Create database
            database_record = DatabaseRecord(database_name=DATABASE_NAME)
            create_db_op = CreateDatabaseOperation(database_record)
            store.maintenance.server.send(create_db_op)
            print(f"Database '{DATABASE_NAME}' created successfully!")
        else:
            print(f"Database '{DATABASE_NAME}' already exists.")
    except Exception as e:
        print(f"Error checking/creating database: {e}")
        # If we can't check, we'll try to use it anyway
        # RavenDB might auto-create it on first use


def generate_google_maps_link(latitude: float, longitude: float) -> str:
    """Generate a Google Maps link for the given coordinates."""
    return f"https://www.google.com/maps/search/?api=1&query={latitude},{longitude}"


def convert_to_response(
    charger: EVCharger, distance: float = None
) -> EVChargerResponse:
    """
    Convert EVCharger document to EVChargerResponse. If distance is provided, include it in the response.
    Distance is provided if the EVCharger was queried using a spatial query.
    """
    latitude = charger.location.latitude
    longitude = charger.location.longitude
    google_maps_link = (
        generate_google_maps_link(latitude, longitude)
        if latitude and longitude
        else None
    )

    return EVChargerResponse(
        name=charger.name,
        operator_name=charger.operator_name,
        address=charger.address,
        latitude=latitude,
        longitude=longitude,
        charger_types=charger.charger_types,
        power_kw=charger.power_kw,
        num_ports=charger.num_ports,
        available_24_7=charger.available_24_7,
        distance=distance,
        google_maps_link=google_maps_link,
    )


@app.on_event("startup")
async def startup_event():
    """Initialize database and seed data on startup."""
    # Ensure database exists
    ensure_database_exists()

    # Create spatial index
    EVChargers_SpatialIndex().execute(store)

    with store.open_session() as session:
        # Check if data already exists
        existing = list(session.query(object_type=EVCharger).take(1))

        if not existing:
            print("Seeding database with sample EV charger data...")
            for charger in SAMPLE_CHARGERS:
                session.store(charger)
            session.save_changes()
            print(f"Seeded {len(SAMPLE_CHARGERS)} EV chargers")
        else:
            print("Database already contains data")


@app.on_event("shutdown")
async def shutdown_event():
    """Clean up resources on shutdown."""
    store.close()


# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
async def root():
    """Serve the frontend HTML page."""
    return FileResponse("static/index.html")


@app.get("/api/chargers", response_model=List[EVChargerResponse])
async def get_all_chargers():
    """Get all EV chargers."""
    with store.open_session() as session:
        chargers = list(session.query(object_type=EVCharger))
        return [convert_to_response(c) for c in chargers]


@app.post("/api/search/radius", response_model=List[EVChargerResponse])
async def search_by_radius(request: SearchByRadiusRequest):
    """
    Search EV chargers within a radius from a point.

    Args:
        request: Contains latitude, longitude, and radius in kilometers

    Returns:
        List of EV chargers within the specified radius, sorted by distance
    """
    with store.open_session() as session:
        # Use RavenDB spatial query with the spatial index
        query = session.query_index_type(EVChargers_SpatialIndex, EVCharger)

        # Spatial search within radius using within_radius
        results = list(
            query.within_radius_of(
                "location",
                request.radius_km,
                request.latitude,
                request.longitude,
                SpatialUnits.KILOMETERS,
            ).order_by_distance("location", request.latitude, request.longitude)
        )

        # Get distances
        response = []
        for charger in results:
            # Get distance metadata
            metadata = session.advanced.get_metadata_for(charger)
            distance = metadata.get("@spatial", {}).get("Distance")
            response.append(convert_to_response(charger, distance))

        return response


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
