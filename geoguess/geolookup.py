import json
from shapely.geometry import shape, Point
from shapely.strtree import STRtree

def load_countries(path="data/countries.geojson"):
    with open(path) as f:
        data = json.load(f)
    countries = []
    for feature in data["features"]:
        geom = shape(feature["geometry"])
        name = feature["properties"]["ADMIN"]  # field name depends on source
        countries.append((geom, name))
    geoms = [g for g, _ in countries]
    tree = STRtree(geoms)
    return countries, tree

def lookup_country(lat, lng, countries, tree):
    point = Point(lng, lat)  # (long, lat)
    candidates = tree.query(point)
    for idx in candidates:
        geom, name = countries[idx]
        if geom.contains(point):
            return name
    return "Water"