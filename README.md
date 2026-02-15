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
- Seeds 20 sample flats across Paris
- Creates a spatial index for geospatial queries

---

## RavenDB Geospatial Queries

This demo showcases two main geospatial query patterns in RavenDB:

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

Find all flats within a custom polygon area using WKT (Well-Known Text) format.

**Query Code:**
```python
query = session.query_index_type(Flats_SpatialIndex, Flat)

# Search within polygon using WKT
query = query.spatial(
    "location",
    lambda criteria: criteria.within(wkt_polygon)
)

# Optional: sort by distance from center
if center_latitude and center_longitude:
    query = query.order_by_distance("location", center_latitude, center_longitude)

results = list(query)
```

**API Endpoint:**
```bash
POST /api/search/polygon
{
  "wkt": "POLYGON((2.3 48.8, 2.4 48.8, 2.4 48.9, 2.3 48.9, 2.3 48.8))",
  "sort_by": "distance",
  "center_latitude": 48.85,
  "center_longitude": 2.35
}
```

### 3. Spatial Index Definition

RavenDB requires a spatial index to perform geospatial queries efficiently:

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

The index is created automatically on startup:
```python
Flats_SpatialIndex().execute(store)
```

---

## Key Features Demonstrated

✅ **Spatial Indexing** - Automatic indexing of latitude/longitude coordinates
✅ **Radius Queries** - Find documents within X kilometers from a point
✅ **Polygon Queries** - Find documents within custom polygon boundaries (WKT)
✅ **Distance Calculation** - Automatic distance metadata in query results
✅ **Sorting** - Sort by distance or other fields (price, etc.)
✅ **Multiple Sort Options** - Distance-based or price-based sorting

---

## Sample Data

The demo includes **20 rental flats** across Paris:
- Central Paris (Le Marais, Louvre, Saint-Germain, Bastille, Champs-Élysées, Montmartre, Latin Quarter, Eiffel Tower)
- Outer arrondissements (Passy, Canal Saint-Martin, Belleville, Buttes-Chaumont, Bercy, Auteuil)
- Near suburbs (Boulogne-Billancourt, Montreuil, Vincennes, Issy-les-Moulineaux, Neuilly-sur-Seine)

Each flat includes:
- Title, address, location (lat/lng)
- Price per month, bedrooms, bathrooms
- Area (sqm), furnished status
- Availability date, description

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

