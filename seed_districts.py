from models import District

# Approximate Paris arrondissement boundaries
# These are simplified polygons based on general geographic areas
# For production use, obtain precise boundaries from OpenStreetMap or official GIS sources

# Paris center coordinates: approximately 48.8566° N, 2.3522° E

SAMPLE_DISTRICTS = [
    # 1st Arrondissement - Louvre (Central Paris, west of center)
    District(
        name="1st Arrondissement - Louvre",
        arrondissement_number=1,
        boundary_wkt="POLYGON((2.3200 48.8550, 2.3420 48.8550, 2.3450 48.8600, 2.3420 48.8640, 2.3300 48.8650, 2.3200 48.8620, 2.3200 48.8550))",
        description="Historic center of Paris, home to the Louvre Museum, Tuileries Garden, and Palais Royal",
        population=16000
    ),

    # 2nd Arrondissement - Bourse
    District(
        name="2nd Arrondissement - Bourse",
        arrondissement_number=2,
        boundary_wkt="POLYGON((2.3300 48.8650, 2.3420 48.8640, 2.3500 48.8680, 2.3480 48.8720, 2.3380 48.8730, 2.3300 48.8700, 2.3300 48.8650))",
        description="Financial district, historic covered passages, Opéra-Comique, and Sentier garment district",
        population=20000
    ),

    # 3rd Arrondissement - Temple
    District(
        name="3rd Arrondissement - Temple",
        arrondissement_number=3,
        boundary_wkt="POLYGON((2.3450 48.8640, 2.3600 48.8650, 2.3650 48.8680, 2.3620 48.8720, 2.3500 48.8730, 2.3480 48.8720, 2.3500 48.8680, 2.3450 48.8640))",
        description="Northern Marais, Arts et Métiers museum, trendy boutiques, and historic Jewish quarter",
        population=34000
    ),

    # 4th Arrondissement - Hôtel-de-Ville
    District(
        name="4th Arrondissement - Hôtel-de-Ville",
        arrondissement_number=4,
        boundary_wkt="POLYGON((2.3450 48.8500, 2.3650 48.8510, 2.3720 48.8560, 2.3700 48.8620, 2.3600 48.8650, 2.3450 48.8640, 2.3420 48.8600, 2.3450 48.8500))",
        description="Le Marais district, Notre-Dame Cathedral, Place des Vosges, and historic Jewish quarter",
        population=28000
    ),

    # 5th Arrondissement - Panthéon
    District(
        name="5th Arrondissement - Panthéon",
        arrondissement_number=5,
        boundary_wkt="POLYGON((2.3300 48.8350, 2.3550 48.8340, 2.3650 48.8380, 2.3600 48.8480, 2.3450 48.8500, 2.3350 48.8480, 2.3300 48.8420, 2.3300 48.8350))",
        description="Latin Quarter, Sorbonne University, Panthéon, and Jardin des Plantes",
        population=58000
    ),

    # 6th Arrondissement - Luxembourg
    District(
        name="6th Arrondissement - Luxembourg",
        arrondissement_number=6,
        boundary_wkt="POLYGON((2.3100 48.8400, 2.3300 48.8350, 2.3300 48.8420, 2.3350 48.8480, 2.3250 48.8520, 2.3150 48.8500, 2.3100 48.8450, 2.3100 48.8400))",
        description="Luxembourg Gardens, Saint-Germain-des-Prés, cafés, art galleries, and Senate",
        population=41000
    ),

    # 7th Arrondissement - Palais-Bourbon
    District(
        name="7th Arrondissement - Palais-Bourbon",
        arrondissement_number=7,
        boundary_wkt="POLYGON((2.2850 48.8450, 2.3200 48.8450, 2.3250 48.8520, 2.3200 48.8620, 2.3100 48.8650, 2.2950 48.8640, 2.2850 48.8580, 2.2850 48.8450))",
        description="Eiffel Tower, Les Invalides, Musée d'Orsay, and government buildings",
        population=51000
    ),

    # 8th Arrondissement - Élysée
    District(
        name="8th Arrondissement - Élysée",
        arrondissement_number=8,
        boundary_wkt="POLYGON((2.2950 48.8640, 2.3100 48.8650, 2.3200 48.8700, 2.3300 48.8750, 2.3250 48.8800, 2.3100 48.8820, 2.2950 48.8780, 2.2900 48.8720, 2.2950 48.8640))",
        description="Champs-Élysées, Arc de Triomphe, Grand Palais, Élysée Palace, and luxury shopping",
        population=36000
    ),

    # 9th Arrondissement - Opéra
    District(
        name="9th Arrondissement - Opéra",
        arrondissement_number=9,
        boundary_wkt="POLYGON((2.3300 48.8700, 2.3380 48.8730, 2.3450 48.8760, 2.3420 48.8800, 2.3350 48.8820, 2.3250 48.8800, 2.3300 48.8750, 2.3300 48.8700))",
        description="Opéra Garnier, Galeries Lafayette, Pigalle, and entertainment district",
        population=60000
    ),

    # 10th Arrondissement - Enclos-St-Laurent
    District(
        name="10th Arrondissement - Enclos-St-Laurent",
        arrondissement_number=10,
        boundary_wkt="POLYGON((2.3380 48.8730, 2.3500 48.8730, 2.3620 48.8720, 2.3650 48.8780, 2.3600 48.8820, 2.3500 48.8850, 2.3420 48.8840, 2.3350 48.8820, 2.3420 48.8800, 2.3450 48.8760, 2.3380 48.8730))",
        description="Canal Saint-Martin, Gare du Nord, Gare de l'Est, and trendy cafés",
        population=83000
    ),

    # 11th Arrondissement - Popincourt
    District(
        name="11th Arrondissement - Popincourt",
        arrondissement_number=11,
        boundary_wkt="POLYGON((2.3620 48.8720, 2.3650 48.8680, 2.3750 48.8650, 2.3850 48.8680, 2.3900 48.8720, 2.3880 48.8780, 2.3800 48.8820, 2.3700 48.8840, 2.3650 48.8780, 2.3620 48.8720))",
        description="Bastille, Oberkampf, République, vibrant nightlife, and diverse neighborhoods",
        population=141000
    ),

    # 12th Arrondissement - Reuilly
    District(
        name="12th Arrondissement - Reuilly",
        arrondissement_number=12,
        boundary_wkt="POLYGON((2.3720 48.8560, 2.3850 48.8520, 2.4000 48.8550, 2.4100 48.8600, 2.4050 48.8680, 2.3900 48.8720, 2.3850 48.8680, 2.3750 48.8650, 2.3650 48.8680, 2.3600 48.8650, 2.3700 48.8620, 2.3720 48.8560))",
        description="Gare de Lyon, Bercy, Bois de Vincennes, modern developments, and sports venues",
        population=140000
    ),

    # 13th Arrondissement - Gobelins
    District(
        name="13th Arrondissement - Gobelins",
        arrondissement_number=13,
        boundary_wkt="POLYGON((2.3450 48.8200, 2.3650 48.8180, 2.3850 48.8220, 2.3900 48.8300, 2.3850 48.8380, 2.3650 48.8380, 2.3550 48.8340, 2.3450 48.8280, 2.3450 48.8200))",
        description="Chinatown, Bibliothèque Nationale, modern architecture, and multicultural district",
        population=178000
    ),

    # 14th Arrondissement - Observatoire
    District(
        name="14th Arrondissement - Observatoire",
        arrondissement_number=14,
        boundary_wkt="POLYGON((2.3000 48.8200, 2.3300 48.8180, 2.3450 48.8200, 2.3450 48.8280, 2.3300 48.8350, 2.3100 48.8400, 2.3000 48.8350, 2.2950 48.8280, 2.3000 48.8200))",
        description="Montparnasse, Catacombs, Observatory, artistic heritage, and cafés",
        population=132000
    ),

    # 15th Arrondissement - Vaugirard
    District(
        name="15th Arrondissement - Vaugirard",
        arrondissement_number=15,
        boundary_wkt="POLYGON((2.2650 48.8300, 2.3000 48.8200, 2.2950 48.8280, 2.3000 48.8350, 2.3100 48.8400, 2.3100 48.8450, 2.3000 48.8500, 2.2850 48.8520, 2.2700 48.8480, 2.2650 48.8400, 2.2650 48.8300))",
        description="Largest arrondissement, residential area, Parc André Citroën, and Montparnasse Tower",
        population=225000
    ),

    # 16th Arrondissement - Passy
    District(
        name="16th Arrondissement - Passy",
        arrondissement_number=16,
        boundary_wkt="POLYGON((2.2400 48.8450, 2.2650 48.8400, 2.2700 48.8480, 2.2850 48.8520, 2.2850 48.8580, 2.2950 48.8640, 2.2900 48.8720, 2.2800 48.8780, 2.2650 48.8820, 2.2500 48.8780, 2.2400 48.8700, 2.2350 48.8600, 2.2400 48.8450))",
        description="Upscale residential area, Trocadéro, Bois de Boulogne, museums, and embassies",
        population=161000
    ),

    # 17th Arrondissement - Batignolles-Monceau
    District(
        name="17th Arrondissement - Batignolles-Monceau",
        arrondissement_number=17,
        boundary_wkt="POLYGON((2.2900 48.8720, 2.2950 48.8780, 2.3100 48.8820, 2.3200 48.8880, 2.3250 48.8940, 2.3200 48.9000, 2.3100 48.9020, 2.2950 48.8980, 2.2850 48.8920, 2.2800 48.8850, 2.2800 48.8780, 2.2900 48.8720))",
        description="Parc Monceau, Batignolles village, diverse neighborhoods, and residential areas",
        population=166000
    ),

    # 18th Arrondissement - Butte-Montmartre
    District(
        name="18th Arrondissement - Butte-Montmartre",
        arrondissement_number=18,
        boundary_wkt="POLYGON((2.3200 48.8800, 2.3350 48.8780, 2.3500 48.8820, 2.3600 48.8900, 2.3550 48.8980, 2.3400 48.9020, 2.3250 48.9000, 2.3150 48.8920, 2.3200 48.8800))",
        description="Montmartre hill, Sacré-Cœur Basilica, artistic neighborhood, and Pigalle nightlife district",
        population=184000
    ),

    # 19th Arrondissement - Buttes-Chaumont
    District(
        name="19th Arrondissement - Buttes-Chaumont",
        arrondissement_number=19,
        boundary_wkt="POLYGON((2.3500 48.8850, 2.3600 48.8820, 2.3700 48.8840, 2.3800 48.8820, 2.3900 48.8850, 2.4000 48.8900, 2.4050 48.8980, 2.3950 48.9050, 2.3850 48.9080, 2.3700 48.9060, 2.3600 48.9000, 2.3550 48.8980, 2.3600 48.8900, 2.3500 48.8850))",
        description="Parc des Buttes-Chaumont, La Villette, Cité des Sciences, multicultural and vibrant",
        population=181000
    ),

    # 20th Arrondissement - Ménilmontant
    District(
        name="20th Arrondissement - Ménilmontant",
        arrondissement_number=20,
        boundary_wkt="POLYGON((2.3800 48.8820, 2.3880 48.8780, 2.3900 48.8720, 2.4050 48.8680, 2.4100 48.8720, 2.4150 48.8800, 2.4100 48.8880, 2.4000 48.8900, 2.3900 48.8850, 2.3800 48.8820))",
        description="Père Lachaise Cemetery, Belleville, Ménilmontant, artistic and bohemian atmosphere",
        population=190000
    ),
]

# Instructions for getting real district boundaries:
#
# 1. Using OpenStreetMap Overpass API:
#    Query: [out:json];area["name"="Paris"]["admin_level"="8"];out geom;
#    Then convert the GeoJSON to WKT format
#
# 2. Using Python libraries:
#    - OSMnx: Download administrative boundaries
#    - Shapely: Convert geometries to WKT
#    - GeoPandas: Work with spatial data
#
# 3. Example code to get boundaries:
#    ```python
#    import osmnx as ox
#    from shapely.geometry import shape
#    
#    # Get Paris arrondissements
#    gdf = ox.geocode_to_gdf("Paris, France", which_result=1)
#    
#    # For each arrondissement
#    for idx, row in gdf.iterrows():
#        wkt = row['geometry'].wkt
#        print(f"Arrondissement: {row['name']}")
#        print(f"WKT: {wkt}")
#    ```

