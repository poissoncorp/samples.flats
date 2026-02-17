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

from models import (
    Flat,
    FlatResponse,
    SearchByRadiusRequest,
    SearchByPolygonRequest,
    District,
    DistrictResponse,
    GetDistrictByPointRequest,
)
from seed_data import SAMPLE_FLATS
from seed_districts import SAMPLE_DISTRICTS

# Initialize FastAPI app
app = FastAPI(title="Paris Flat Finder API")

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
DATABASE_NAME = "ParisFlatDB"

# Initialize document store
store = DocumentStore(urls=[RAVENDB_URL], database=DATABASE_NAME)
store.initialize()


# Define spatial index for flats
class Flats_SpatialIndex(AbstractIndexCreationTask):
    """Spatial index for flat locations."""
    def __init__(self):
        super().__init__()
        self.map = """
        from flat in docs.Flats
        select new {
            flat.title,
            flat.address,
            flat.price_per_month,
            location = this.CreateSpatialField(flat.location.latitude, flat.location.longitude)
        }
        """


# Define spatial index for districts with polygon boundaries
class Districts_SpatialIndex(AbstractIndexCreationTask):
    """
    Spatial index for district boundaries using WKT polygons.
    This enables reverse geocoding: given a point, find which district it belongs to.
    """
    def __init__(self):
        super().__init__()
        self.map = """
        from district in docs.Districts
        select new {
            district.name,
            district.arrondissement_number,
            boundary = this.CreateSpatialField(district.boundary_wkt)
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
    flat: Flat, distance: float = None
) -> FlatResponse:
    """
    Convert Flat document to FlatResponse. If distance is provided, include it in the response.
    Distance is provided if the Flat was queried using a spatial query.
    """
    latitude = flat.location.latitude
    longitude = flat.location.longitude
    google_maps_link = (
        generate_google_maps_link(latitude, longitude)
        if latitude and longitude
        else None
    )

    return FlatResponse(
        title=flat.title,
        address=flat.address,
        latitude=latitude,
        longitude=longitude,
        price_per_month=flat.price_per_month,
        bedrooms=flat.bedrooms,
        bathrooms=flat.bathrooms,
        area_sqm=flat.area_sqm,
        furnished=flat.furnished,
        available_from=flat.available_from,
        description=flat.description,
        distance=distance,
        google_maps_link=google_maps_link,
    )


@app.on_event("startup")
async def startup_event():
    """Initialize database and seed data on startup."""
    # Ensure database exists
    ensure_database_exists()

    # Create spatial indexes
    Flats_SpatialIndex().execute(store)
    Districts_SpatialIndex().execute(store)

    with store.open_session() as session:
        # Check if flat data already exists
        existing_flats = list(session.query(object_type=Flat).take(1))

        if not existing_flats:
            print("Seeding database with sample flat data...")
            for flat in SAMPLE_FLATS:
                session.store(flat)
            session.save_changes()
            print(f"Seeded {len(SAMPLE_FLATS)} flats")
        else:
            print("Flat data already exists")

        # Check if district data already exists
        existing_districts = list(session.query(object_type=District).take(1))

        if not existing_districts:
            print("Seeding database with district boundary data...")
            for district in SAMPLE_DISTRICTS:
                session.store(district)
            session.save_changes()
            print(f"Seeded {len(SAMPLE_DISTRICTS)} districts")
        else:
            print("District data already exists")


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


@app.get("/api/flats", response_model=List[FlatResponse])
async def get_all_flats():
    """Get all flats."""
    with store.open_session() as session:
        flats = list(session.query(object_type=Flat))
        return [convert_to_response(f) for f in flats]


@app.post("/api/search/radius", response_model=List[FlatResponse])
async def search_by_radius(request: SearchByRadiusRequest):
    """
    Search flats within a radius from a point.

    Args:
        request: Contains latitude, longitude, radius in kilometers, and sort_by option

    Returns:
        List of flats within the specified radius, sorted by distance or price
    """
    with store.open_session() as session:
        # Use RavenDB spatial query with the spatial index
        query = session.query_index_type(Flats_SpatialIndex, Flat)

        # Spatial search within radius
        query = query.within_radius_of(
            "location",
            request.radius_km,
            request.latitude,
            request.longitude,
            SpatialUnits.KILOMETERS,
        )

        # Apply sorting based on request
        if request.sort_by == "price":
            # Sort by price, then by distance
            query = query.order_by("price_per_month")
        else:
            # Default: sort by distance
            query = query.order_by_distance("location", request.latitude, request.longitude)

        results = list(query)

        # Get distances
        response = []
        for flat in results:
            # Get distance metadata
            metadata = session.advanced.get_metadata_for(flat)
            distance = metadata.get("@spatial", {}).get("Distance")
            response.append(convert_to_response(flat, distance))

        return response


@app.post("/api/search/polygon", response_model=List[FlatResponse])
async def search_by_polygon(request: SearchByPolygonRequest):
    """
    Search flats within a polygon area.

    Args:
        request: Contains WKT polygon string, sort_by option, and optional center coordinates

    Returns:
        List of flats within the specified polygon, sorted by distance or price
    """
    with store.open_session() as session:
        # Use RavenDB spatial query with the spatial index
        query = session.query_index_type(Flats_SpatialIndex, Flat)

        # Spatial search within polygon using WKT
        query = query.spatial(
            "location",
            lambda criteria: criteria.within(request.wkt)
        )

        # Apply sorting based on request
        if request.sort_by == "price":
            # Sort by price
            query = query.order_by("price_per_month")
        elif request.center_latitude is not None and request.center_longitude is not None:
            # Sort by distance from center if provided
            query = query.order_by_distance("location", request.center_latitude, request.center_longitude)

        results = list(query)

        # Get distances if center is provided
        response = []
        for flat in results:
            distance = None
            if request.center_latitude is not None and request.center_longitude is not None:
                # Get distance metadata
                metadata = session.advanced.get_metadata_for(flat)
                distance = metadata.get("@spatial", {}).get("Distance")
            response.append(convert_to_response(flat, distance))

        return response


@app.get("/api/districts")
async def get_all_districts():
    """
    Get all districts with their boundary polygons.

    Returns all Paris arrondissements with their WKT polygon boundaries
    for display on the map.

    Returns:
        List of all districts with their geometries
    """
    with store.open_session() as session:
        districts = list(session.query(object_type=District))

        return [{
            "name": district.name,
            "arrondissement_number": district.arrondissement_number,
            "description": district.description,
            "population": district.population,
            "boundary_wkt": district.boundary_wkt
        } for district in districts]


@app.post("/api/district/by-point", response_model=DistrictResponse)
async def get_district_by_point(request: GetDistrictByPointRequest):
    """
    Reverse geocoding: Find which district contains the given point.

    This demonstrates point-in-polygon spatial queries in RavenDB.
    When you click on a flat or any point on the map, this endpoint
    returns which district/arrondissement that point belongs to.

    Args:
        request: Contains latitude and longitude of the point

    Returns:
        District information if point is within a district boundary, 404 otherwise
    """
    with store.open_session() as session:
        # Use RavenDB spatial query with the district spatial index
        query = session.query_index_type(Districts_SpatialIndex, District)

        # Spatial search: find districts where the point is WITHIN the boundary polygon
        # This is the reverse of polygon search - instead of finding points in a polygon,
        # we're finding which polygon contains a point
        point_wkt = f"POINT({request.longitude} {request.latitude})"

        query = query.spatial(
            "boundary",
            lambda criteria: criteria.within(point_wkt)
        )

        results = list(query)

        if results:
            # Return the first matching district (should only be one)
            district = results[0]
            return DistrictResponse(
                name=district.name,
                arrondissement_number=district.arrondissement_number,
                description=district.description,
                population=district.population,
            )
        else:
            # No district found for this point
            from fastapi import HTTPException
            raise HTTPException(
                status_code=404,
                detail=f"No district found for coordinates ({request.latitude}, {request.longitude})"
            )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
