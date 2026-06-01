from geoalchemy2.shape import to_shape

def region_to_geojson(region):

    geom = to_shape(region.geometry)

    return {
        "type": "Feature",
        "geometry": geom.__geo_interface__,
        "properties": {
            "id": region.id,
            "name": region.name
        }
    }