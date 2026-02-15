# Quick Start Guide

Get the Paris Restaurant Finder up and running in 2 simple steps!

**No RavenDB installation needed!** This app uses the public RavenDB Live Test Server at http://live-test.ravendb.net.

## Step 1: Run the Application

Double-click `run_app.bat` or run:
```bash
uv run python main.py
```

The application will:
- Connect to RavenDB Live Test Server (http://live-test.ravendb.net)
- Create the "RestaurantDB" database
- Seed 15 sample restaurants across 3 Paris districts
- Start the web server on http://localhost:8000

## Step 2: Explore!

Open your browser to http://localhost:8000

### Try These Features:

**🎯 Radius Search**
1. Click anywhere on the map to set a search center
2. Adjust the radius (default: 2 km)
3. Click "Search by Radius"
4. See restaurants within that circle!

**📍 District Search**
1. Select a district from the dropdown:
   - Le Marais (5 restaurants)
   - Montmartre (5 restaurants)
   - Latin Quarter (5 restaurants)
2. See all restaurants in that district highlighted

**🗺️ Interactive Map**
- Click on any marker to see restaurant details
- Click on restaurant cards in the sidebar to open their map popup
- The map automatically zooms to fit all results

## What's Included?

- **15 Real Paris Restaurants** with actual addresses and coordinates
- **3 Search Methods**: Radius, WKT Polygon (districts), and View All
- **Geospatial Queries** powered by RavenDB's spatial indexing
- **Distance Calculation** showing how far each restaurant is from your search point

## Troubleshooting

**Can't connect to RavenDB?**
- Make sure you have an internet connection
- The app uses RavenDB Live Test Server at http://live-test.ravendb.net
- Check the console for connection errors

**No restaurants showing?**
- Check the browser console for errors
- Verify the backend is running on http://localhost:8000
- Check that the database was seeded (look for "Seeded 15 restaurants" in the console)

**Port already in use?**
- Change the port in `main.py` (last line: `uvicorn.run(app, host="0.0.0.0", port=8000)`)
- Or stop the process using that port

## Next Steps

- Modify `seed_data.py` to add your own restaurants
- Adjust the district WKT polygons in `static/index.html`
- Check out the API documentation at http://localhost:8000/docs
- Sign up for your own RavenDB Cloud instance at https://cloud.ravendb.net for production use

Enjoy exploring Paris restaurants! 🍽️🗼

