import requests


def compute_distance_matrix(
    locations,
):

    coordinates = ";".join(
        [
            f"{lng},{lat}"
            for lat, lng in locations
        ]
    )

    url = (
        "http://router.project-osrm.org"
        "/table/v1/driving/"
        f"{coordinates}"
    )

    response = requests.get(
        url,
        params={
            "annotations":
                "distance"
        }
    )

    data = response.json()

    return [
        [
            int(value)
            for value in row
        ]
        for row in data[
            "distances"
        ]
    ]