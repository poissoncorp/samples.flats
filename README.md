# Paris Flat Finder - RavenDB Geospatial Demo

A demonstration of RavenDB's geospatial capabilities for searching rental apartments in Paris using spatial queries.

## Quick Start

### Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd RavenDBGeospatial
```

2. **Install dependencies**
```bash
uv sync
```

### Running the Application

```bash
uv run python main.py
```

Open your browser at `http://localhost:8000`

The app automatically:
- Connects to RavenDB Live Test Server (no local installation needed)
- Creates the database `ParisFlatDB`
- Seeds 35 sample flats across Paris
- Seeds district boundaries for reverse geocoding
- Creates spatial indexes for geospatial queries

---

## RavenDB Geospatial Queries

This demo showcases four main geospatial query patterns in RavenDB:

### 1. Radius Search (Circle)

Find all flats within a specific distance from a point.

**Query Code:**
```python
query = session.query_index_type(Flats_SpatialIndex, Flat)

# Search within radius
query = query.within_radius_of(
    "location",
    radius_km,
    latitude,
    longitude,
    SpatialUnits.KILOMETERS,
)

# Sort by distance from center
query = query.order_by_distance("location", latitude, longitude)

results = list(query)

# Get distance metadata
for flat in results:
    metadata = session.advanced.get_metadata_for(flat)
    distance = metadata.get("@spatial", {}).get("Distance")
```

**API Endpoint:**
```bash
POST /api/search/radius
{
  "latitude": 48.8566,
  "longitude": 2.3522,
  "radius_km": 2.0,
  "sort_by": "distance"  # or "price"
}
```

### 2. Polygon Search (Custom Area)

Find all flats within a custom polygon area using WKT (Well-Known Text) format. Users can draw custom polygons on the map or select predefined district boundaries.

**Query Code:**
```python
query = session.query_index_type(Flats_SpatialIndex, Flat)

# Search within polygon using WKT
query = query.spatial(
    "location",
    lambda criteria: criteria.within(wkt_polygon)
)

# Sort by price or distance from center
if sort_by == "price":
    query = query.order_by("price_per_month")
elif center_latitude and center_longitude:
    query = query.order_by_distance("location", center_latitude, center_longitude)

results = list(query)
```

**API Endpoint:**
```bash
POST /api/search/polygon
{
  "wkt": "POLYGON((2.3 48.8, 2.4 48.8, 2.4 48.9, 2.3 48.9, 2.3 48.8))",
  "sort_by": "price",  # or "distance"
  "center_latitude": 48.85,  # optional, for distance sorting
  "center_longitude": 2.35   # optional, for distance sorting
}
```

**UI Features:**
- Interactive polygon drawing with draggable points
- District selector to use predefined boundaries
- Visual polygon display on map

### 3. District Search

Search for flats within a specific Paris arrondissement. This uses the polygon search with predefined district boundaries, always sorted by price.

**Query Code:**
```python
# Uses the same polygon search endpoint
query = session.query_index_type(Flats_SpatialIndex, Flat)

query = query.spatial(
    "location",
    lambda criteria: criteria.within(district.boundary_wkt)
)

# Always sort by price in district mode
query = query.order_by("price_per_month")

results = list(query)
```

**API Endpoint:**
```bash
POST /api/search/polygon
{
  "wkt": "<district_boundary_wkt>",
  "sort_by": "price"
}
```

**UI Features:**
- District selector dropdown
- Click on map to select district
- Visual district boundaries (shown only in district mode)
- District information popups

### 4. Reverse Geocoding (Point-in-Polygon)

Find which district/arrondissement contains a given point - useful for clicking on a flat or any map location.

**Query Code:**
```python
query = session.query_index_type(Districts_SpatialIndex, District)

# Create a WKT point from coordinates
point_wkt = f"POINT({longitude} {latitude})"

# Find which polygon contains this point
query = query.spatial(
    "boundary",
    lambda criteria: criteria.within(point_wkt)
)

results = list(query)

if results:
    district = results[0]  # Should only be one district per point
    return district
```

**API Endpoint:**
```bash
POST /api/district/by-point
{
  "latitude": 48.8571,
  "longitude": 2.3599
}

# Response:
{
  "name": "4th Arrondissement - Hôtel-de-Ville",
  "arrondissement_number": 4,
  "description": "Le Marais district, Notre-Dame Cathedral",
  "population": 28000
}
```

**Usage:**
- Automatically called when clicking on flats to show district info
- Used in district selection mode

### 5. Spatial Index Definitions

RavenDB requires spatial indexes to perform geospatial queries efficiently:

**Flats Index (Point-based):**
```python
class Flats_SpatialIndex(AbstractIndexCreationTask):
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
```

**Districts Index (Polygon-based):**
```python
class Districts_SpatialIndex(AbstractIndexCreationTask):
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
```

Indexes are created automatically on startup:
```python
Flats_SpatialIndex().execute(store)
Districts_SpatialIndex().execute(store)
```

---

## Key Features Demonstrated

### RavenDB Geospatial Features
✅ **Spatial Indexing** - Automatic indexing of latitude/longitude coordinates and WKT polygons
✅ **Radius Queries** - Find documents within X kilometers from a point
✅ **Polygon Queries** - Find documents within custom polygon boundaries (WKT)
✅ **Reverse Geocoding** - Point-in-polygon queries to find which district contains a point
✅ **Distance Calculation** - Automatic distance metadata in query results
✅ **Flexible Sorting** - Sort by distance, price, or other fields
✅ **Polygon Boundaries** - Store and query complex geographic boundaries using WKT

### Interactive UI Features
✅ **Three Search Modes** - Radius, Polygon Drawing, and District-based search
✅ **Interactive Map** - Click to set search location, draw polygons, or select districts
✅ **Draggable Polygon Points** - Adjust custom search areas dynamically
✅ **District Visualization** - View arrondissement boundaries (in district mode)
✅ **Real-time Results** - Instant search results with map markers
✅ **Google Maps Integration** - Direct links to view properties on Google Maps
✅ **Responsive Design** - Clean, modern UI with results panel

---

## API Endpoints

### GET /api/flats
Get all flats in the database.

**Response:** Array of flat objects with all details

### POST /api/search/radius
Search flats within a radius from a point.

**Request Body:**
```json
{
  "latitude": 48.8566,
  "longitude": 2.3522,
  "radius_km": 3.0,
  "sort_by": "distance"  // or "price"
}
```

### POST /api/search/polygon
Search flats within a polygon area.

**Request Body:**
```json
{
  "wkt": "POLYGON((2.3 48.8, 2.4 48.8, 2.4 48.9, 2.3 48.9, 2.3 48.8))",
  "sort_by": "price",
  "center_latitude": 48.85,  // optional
  "center_longitude": 2.35   // optional
}
```

### GET /api/districts
Get all districts with their boundary polygons.

**Response:** Array of district objects with WKT boundaries

### POST /api/district/by-point
Find which district contains a given point (reverse geocoding).

**Request Body:**
```json
{
  "latitude": 48.8571,
  "longitude": 2.3599
}
```

**Response:** District object or 404 if not found

---

## Sample Data

### Flats
The demo includes **35 rental flats** across Paris and nearby suburbs, covering various neighborhoods including:
- Central Paris (Le Marais, Louvre, Saint-Germain, Bastille, Champs-Élysées, Montmartre, Latin Quarter, Eiffel Tower, Opéra, République, etc.)
- Outer arrondissements (Passy, Canal Saint-Martin, Belleville, Buttes-Chaumont, Bercy, Auteuil, Batignolles, Nation, etc.)
- Near suburbs (Boulogne-Billancourt, Montreuil, Vincennes, Issy-les-Moulineaux, Neuilly-sur-Seine)

Each flat includes:
- Title, address, location (lat/lng)
- Price per month, bedrooms, bathrooms
- Area (sqm), furnished status
- Availability date, description

### Districts
The demo includes **Paris arrondissements** with polygon boundaries for reverse geocoding and district-based search. District boundaries are simplified approximations for demonstration purposes.

**Note:** For production use, obtain precise boundaries from OpenStreetMap or official GIS sources.

---

## Technology Stack

- **Backend**: FastAPI (Python 3.14+)
- **Database**: RavenDB (Live Test Server)
- **Frontend**: HTML/CSS/JavaScript with Leaflet.js
- **Package Manager**: uv

---

## Configuration

**Default RavenDB Connection:**
- URL: `http://live-test.ravendb.net`
- Database: `ParisFlatDB`

**Custom RavenDB Instance (Optional):**
```bash
set RAVENDB_URL=http://localhost:8080
```

**Run RavenDB locally with Docker:**
```bash
docker run -d -p 8080:8080 ravendb/ravendb
```

---

## License

MIT

