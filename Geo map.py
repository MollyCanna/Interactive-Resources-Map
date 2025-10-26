import pandas as pd
import folium
from folium.plugins import MarkerCluster

# 1) Load your CSV
df = pd.read_csv("Geo_data.csv")

# 2) Ensure latitude/longitude are numeric and clean data
df["lat"] = pd.to_numeric(df["lat"], errors="coerce")
df["lon"] = pd.to_numeric(df["lon"], errors="coerce")
df = df.dropna(subset=["lat", "lon"]).copy()

# 3) Center map (average of all points)
center_lat = df["lat"].mean() if not df["lat"].empty else 31.0
center_lon = df["lon"].mean() if not df["lon"].empty else -99.0

# 4) Create base map with dark theme (CartoDB Dark Matter)
m = folium.Map(
    location=[center_lat, center_lon],
    zoom_start=6,
    tiles="CartoDB dark_matter"  # sleek black & gray map style
)

# 5) Optional: cluster markers for clarity
cluster = MarkerCluster().add_to(m)

# 6) Add markers (gray outlines, black centers)
for _, row in df.iterrows():
    if pd.notnull(row["lat"]) and pd.notnull(row["lon"]):
        name = str(row.get("NP", "")).strip() or "(No Name Listed)"
        folium.CircleMarker(
            location=[row["lat"], row["lon"]],
            radius=6,
            popup=folium.Popup(f"<b>{name}</b>", max_width=300),
            tooltip=name,
            color="#d3d3d3",        # light gray border
            fill_color="#000000",   # black fill
            fill=True,
            fill_opacity=0.9
        ).add_to(cluster)

# 7) Save the finished map
m.save("Geo_data_blackgray_map.html")
print("✅ Map saved as Geo_data_blackgray_map.html")
