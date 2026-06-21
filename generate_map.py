import requests
import folium # type: ignore


def generate_route_table(
    route,
    names,
    distance_matrix,
):
    route_info = []

    cumulative_distance = 0

    for i in range(
        len(route) - 1
    ):
        from_idx = route[i]
        to_idx = route[i + 1]

        distance = (
            distance_matrix[from_idx][to_idx]
            / 1000
        )

        cumulative_distance += distance

        route_info.append(
            (
                names[from_idx],
                names[to_idx],
                distance,
                cumulative_distance,
            )
        )

    return route_info


def generate_html_table(
    route_table,
    total_distance,
):
    table_html = """
    <div class="route-info">
        <h2>Optimized Route Table</h2>

        <table>
            <thead>
                <tr>
                    <th>From</th>
                    <th>To</th>
                    <th>Distance (km)</th>
                    <th>Cumulative (km)</th>
                </tr>
            </thead>

            <tbody>
    """

    for row in route_table:
        table_html += f"""
        <tr>
            <td>{row[0]}</td>
            <td>{row[1]}</td>
            <td>{row[2]:.2f}</td>
            <td>{row[3]:.2f}</td>
        </tr>
        """

    table_html += f"""
            </tbody>

            <tfoot>
                <tr>
                    <td colspan="3">
                        <strong>
                            Total Distance
                        </strong>
                    </td>

                    <td>
                        <strong>
                            {total_distance:.2f}
                            km
                        </strong>
                    </td>
                </tr>
            </tfoot>

        </table>
    </div>
    """

    return table_html


def create_complete_html(
    map_html,
    table_html,
):
    return f"""
    <!DOCTYPE html>

    <html>

    <head>

        <title>
            Optimized Route
        </title>

        <style>

        body {{
            margin: 0;
            font-family: Arial;
        }}

        .container {{
            display: flex;
            height: 100vh;
        }}

        .map-container {{
            flex: 1;
        }}

        .table-container {{
            flex: 1;
            padding: 20px;
            overflow-y: auto;
            background: #f5f5f5;
        }}

        table {{
            width: 100%;
            border-collapse: collapse;
            background: white;
        }}

        th,
        td {{
            padding: 12px;
            border-bottom: 1px solid #ddd;
        }}

        th {{
            background: #4CAF50;
            color: white;
        }}

        </style>

    </head>

    <body>

        <div class="container">

            <div class="map-container">
                {map_html}
            </div>

            <div class="table-container">
                {table_html}
            </div>

        </div>

    </body>

    </html>
    """


def plot_route_on_map(
    route,
    coordinates,
    names,
):
    m = folium.Map(
        location=coordinates[0],
        zoom_start=11,
    )

    for order, node in enumerate(
        route[:-1],
        1,
    ):

        icon_html = f"""
        <div style="
            width:25px;
            height:25px;
            border-radius:50%;
            background:white;
            border:2px solid black;
            display:flex;
            align-items:center;
            justify-content:center;
            font-weight:bold;
        ">
            {order}
        </div>
        """

        folium.Marker(
            coordinates[node],
            popup=names[node],
            icon=folium.DivIcon(
                html=icon_html
            ),
        ).add_to(m)

    route_coords = [
        coordinates[i]
        for i in route
    ]

    folium.PolyLine(
        route_coords,
        color="blue",
        weight=4,
    ).add_to(m)

    return m._repr_html_()
