# France EV Charger Finder - Geospatial Search with RavenDB

A demo geospatial application that allows searching for EV charging stations across France using RavenDB's spatial queries, FastAPI backend, and an interactive map frontend.

## Features

- 🗺️ **Interactive Map**: Visualize EV chargers across France on an OpenStreetMap-based interface using Leaflet.js
- 🔋 **Range-Based Search**: Find EV chargers within your remaining battery range from any location
- 🌍 **France-Wide Coverage**: Pre-populated with 18 EV charging stations across 6 major French cities:
  - Paris (3 stations)
  - Lyon (3 stations)
  - Marseille (3 stations)
  - Toulouse (3 stations)
  - Nice (3 stations)
  - Bordeaux (3 stations)
- 🗺️ **Google Maps Integration**: Direct links to navigate to charging stations
- 🔌 **Real-time Results**: Fast geospatial queries powered by RavenDB

## Technology Stack

- **Backend**: FastAPI (Python)
- **Database**: RavenDB with geospatial indexing
- **Frontend**: HTML, CSS, JavaScript with Leaflet.js
- **Package Manager**: uv

## Prerequisites

- Python 3.14+
- uv package manager
- Internet connection (uses RavenDB Cloud free tier)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd RavenDBGeospatial
```

2. Install dependencies using uv:
```bash
uv add fastapi uvicorn ravendb python-multipart
```

## RavenDB Configuration

This application is configured to use **RavenDB Live Test Server** at `http://live-test.ravendb.net`.

**No local RavenDB installation required!** The application connects to the public test instance.

The database "EVChargerDB" will be created automatically when you run the application for the first time.

### Using a Different RavenDB Instance (Optional)

If you want to use your own RavenDB instance, set the environment variable:
```bash
set RAVENDB_URL=http://localhost:8080
```

Or run RavenDB locally with Docker:
```bash
docker run -d -p 8080:8080 -p 38888:38888 ravendb/ravendb
```

## Running the Application

1. Start the FastAPI server:
```bash
uv run python main.py
```

Or using uvicorn directly:
```bash
uv run uvicorn main:app --reload
```

2. Open your browser and navigate to:
```
http://localhost:8000
```

The application will automatically seed the database with sample EV charger data on first run.

## API Endpoints

### Get All EV Chargers
```
GET /api/chargers
```

### Search by Range (Radius)
```
POST /api/search/radius
Content-Type: application/json

{
  "latitude": 48.8566,
  "longitude": 2.3522,
  "radius_km": 50.0
}
```

## Usage

### Range-Based Search
1. Click on the map to set your current location (or manually enter coordinates)
2. Enter your remaining battery range in kilometers
3. Click "Find Chargers in Range"
4. Results will be displayed on the map with a green circle showing your reachable area
5. Click on any charger marker or result card to view details
6. Use the "Open in Google Maps" link to navigate to the charging station

### View All EV Chargers
Click "Show All Chargers" to display all EV charging stations across France.

## Project Structure

```
RavenDBGeospatial/
├── main.py              # FastAPI application and API endpoints
├── models.py            # Data models (EVCharger, GeoPoint, Request/Response models)
├── seed_data.py         # Sample EV charger data across France
├── static/
│   └── index.html       # Frontend with interactive map
├── pyproject.toml       # Project configuration
└── README.md            # This file
```

## Sample Data

The application includes 18 EV charging stations spread across 6 major French cities:

- **Paris**: 3 charging stations (Tesla Supercharger, Belib', Ionity)
- **Lyon**: 3 charging stations (Total Energies, Ionity, Belib')
- **Marseille**: 3 charging stations (Total Energies, Tesla, Fastned)
- **Toulouse**: 3 charging stations (Total Energies, Ionity, Tesla)
- **Nice**: 3 charging stations (Total Energies, Tesla, Ionity)
- **Bordeaux**: 3 charging stations (Total Energies, Ionity, Tesla)

Each EV charger includes:
- Name and operator
- Full address
- Geospatial coordinates (latitude/longitude)
- Charger types (Type 2, CCS, CHAdeMO, Tesla Supercharger)
- Power rating (kW)
- Number of ports
- 24/7 availability
- District

## RavenDB Geospatial Features Used

- **Spatial Indexing**: Automatic indexing of GeoPoint fields
- **Within Radius**: `spatial().within_radius()` for circular area searches
- **WKT Queries**: `spatial().within()` for polygon-based district searches
- **Distance Calculation**: Automatic distance calculation and sorting

## Environment Variables

- `RAVENDB_URL`: RavenDB server URL (default: http://live-test.ravendb.net)

## License

MIT

