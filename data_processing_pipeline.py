
import pandas as pd
import os
from datetime import datetime

def preprocess_csv_files():
    raw_dir = 'data/raw/'
    processed_dir = 'data/processed/'
    
    # Create processed directory if it doesn't exist
    if not os.path.exists(processed_dir):
        os.makedirs(processed_dir)

    # Find all csv files in the raw directory
    csv_files = [f for f in os.listdir(raw_dir) if f.endswith('.csv')]
    
    preprocessed_files = []

    for file_name in csv_files:
        file_path = os.path.join(raw_dir, file_name)
        
        # Load the CSV file
        try:
            df = pd.read_csv(file_path, encoding='utf-8')
        except UnicodeDecodeError:
            df = pd.read_csv(file_path, encoding='cp949')
        
        # Simple preprocessing: fill NaN with 0
        df.fillna(0, inplace=True)
        
        # String column preprocessing: strip whitespace
        for col in df.select_dtypes(include=['object']).columns:
            df[col] = df[col].str.strip()
            
        # Add a timestamp column
        df['processed_at'] = datetime.now()
        
        # Save the processed DataFrame
        processed_file_name = f"preprocessed_{file_name}"
        processed_file_path = os.path.join(processed_dir, processed_file_name)
        df.to_csv(processed_file_path, index=False, encoding='utf-8-sig')
        preprocessed_files.append(processed_file_path)
        
    return preprocessed_files


import geopandas as gpd
import osmnx as ox

def create_bike_routes():
    processed_dir = 'data/processed/'
    
    # 1. Load data
    try:
        stations_df = pd.read_csv(os.path.join(processed_dir, 'preprocessed_bike_elevation.csv'))
        usage_df = pd.read_csv(os.path.join(processed_dir, 'preprocessed_서울특별시 공공자전거 대여이력 정보_2502.csv'))
    except FileNotFoundError as e:
        print(f"Error loading data: {e}. Make sure preprocessing was successful.")
        return None

    # 2. Prepare station coordinates using Station ID
    station_coords = stations_df[['RNTLS_ID', 'LAT', 'LOT']].copy()
    station_coords.rename(columns={'RNTLS_ID': 'ID', 'LAT': '위도', 'LOT': '경도'}, inplace=True)
    station_coords.drop_duplicates(subset='ID', inplace=True)
    # Filter out rows with invalid coordinates
    station_coords = station_coords[(station_coords['위도'] != 0) & (station_coords['경도'] != 0)]
    station_coords.set_index('ID', inplace=True)

    # 3. Clean usage data and determine top routes
    # Remove rows with invalid station IDs (often represented as '\N')
    usage_df.dropna(subset=['대여대여소ID', '반납대여소ID'], inplace=True)
    usage_df = usage_df[(usage_df['대여대여소ID'] != '\\N') & (usage_df['반납대여소ID'] != '\\N')]

    top_routes = usage_df.groupby(['대여대여소ID', '반납대여소ID']).size().nlargest(10).reset_index(name='count')

    # 4. Get coordinates for start and end points
    top_routes = top_routes.merge(station_coords, left_on='대여대여소ID', right_index=True, how='inner') \
                           .rename(columns={'위도': 'start_lat', '경도': 'start_lon'})
    top_routes = top_routes.merge(station_coords, left_on='반납대여소ID', right_index=True, how='inner') \
                           .rename(columns={'위도': 'end_lat', '경도': 'end_lon'})

    if top_routes.empty:
        print("Could not find matching coordinates for the top routes. Please check the station ID consistency.")
        return None

    # 5. Download graph for Seoul
    print("Downloading road network for Seoul... (This may take a while)")
    place_name = "Seoul, South Korea"
    G = ox.graph_from_place(place_name, network_type='bike')
    G = ox.add_edge_speeds(G)
    G = ox.add_edge_travel_times(G)


    # 6. Apply priority weights (customize travel time)
    for u, v, k, data in G.edges(keys=True, data=True):
        if 'highway' in data:
            if data['highway'] == 'cycleway':
                data['travel_time'] /= 2.0  # Halve travel time for cycleways (highest priority)
            elif data['highway'] in ['residential', 'living_street', 'tertiary']:
                data['travel_time'] /= 1.5  # Reduce travel time for secondary roads
    
    # 7. Calculate routes
    all_routes = []
    for index, row in top_routes.iterrows():
        try:
            start_node = ox.nearest_nodes(G, row['start_lon'], row['start_lat'])
            end_node = ox.nearest_nodes(G, row['end_lon'], row['end_lat'])
            
            # Using travel_time as weight for routing
            route = ox.shortest_path(G, start_node, end_node, weight='travel_time')
            
            if route:
                # Get the geometry of the route
                route_gdf = ox.routing.route_to_gdf(G, route, weight='travel_time')
                all_routes.append(route_gdf)

        except Exception as e:
            print(f"Could not find a route for {row['대여대여소ID']} to {row['반납대여소ID']}: {e}")

    # 8. Save as GeoJSON
    if not all_routes:
        print("No routes were calculated. Cannot save GeoJSON.")
        return None
        
    # Combine all route GeoDataFrames
    combined_routes_gdf = pd.concat(all_routes)
    combined_routes_gdf.crs = "EPSG:4326"
    
    output_path = os.path.join(processed_dir, 'bike_routes_priority.geojson')
    combined_routes_gdf.to_file(output_path, driver='GeoJSON')
    
    return output_path

if __name__ == "__main__":
    # Step 1: Preprocess data
    preprocessed_files = preprocess_csv_files()
    print("--- Preprocessed Files ---")
    for f in preprocessed_files:
        print(f)
    print("\nStep 1: Preprocessing complete.\n")

    # Step 2: Create bike routes
    print("--- Generating Bike Routes ---")
    route_file = create_bike_routes()
    if route_file:
        print(f"\nStep 2: Route generation complete.")
        print(f"Generated route file: {route_file}")


