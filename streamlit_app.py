import streamlit as st
import pandas as pd
from geopy.geocoders import Nominatim

from backend.distance_matrix import (
    compute_distance_matrix,
)

from backend.tsp_solver import (
    solve_tsp,
)

from backend.custom_solver import (
    naive,
    nearest_neighbor,
    two_opt,
    calculate_route_distance
)

from generate_map import (
    plot_route_on_map,
    generate_route_table,
    generate_html_table,
    create_complete_html,
)


# Page Config

st.set_page_config(
    page_title="Route Optimizer",
    layout="wide",
)

st.title("Route Optimizer")

st.markdown(
    """
    Enter locations by name.
    
    Note: Try to add with a proper city name.

    Example:

    - Hebbal Bangalore
    - Whitefield Bangalore
    - Electronic City Bangalore
    """
)


# Session State

if "locations" not in st.session_state:
    st.session_state.locations = []

# --------------------------------
# Geocoder
# --------------------------------

geolocator = Nominatim(
    user_agent="route_optimizer"
)

# --------------------------------
# Add Location
# --------------------------------

location_name = st.text_input(
    "Location Name"
)

if st.button("Add Location"):

    if location_name:

        location = geolocator.geocode(
            location_name
        )

        if location:

            st.session_state.locations.append(
                {
                    "name": location_name,
                    "lat": location.latitude,
                    "lng": location.longitude,
                }
            )

            st.success(
                f"Added {location_name}"
            )

        else:

            st.error(
                "Location not found"
            )

# --------------------------------
# Show Added Locations
# --------------------------------

st.subheader("Added Locations")

if not st.session_state.locations:

    st.info(
        "No locations added yet."
    )

else:

    for idx, location in enumerate(
        st.session_state.locations
    ):

        col1, col2 = st.columns(
            [8, 1]
        )

        with col1:

            st.write(
                f"{idx + 1}. "
                f"{location['name']}"
            )

        with col2:

            if st.button(
                "❌",
                key=f"remove_{idx}",
            ):

                st.session_state.locations.pop(
                    idx
                )

                st.rerun()

# --------------------------------
# Optimize Route
# --------------------------------

if st.button("Optimize Route"):

    if (
        len(
            st.session_state.locations
        )
        < 2
    ):

        st.error(
            "Add at least 2 locations."
        )

    else:

        coordinates = [

            (
                location["lat"],
                location["lng"],
            )

            for location in
            st.session_state.locations

        ]

        names = [

            location["name"]

            for location in
            st.session_state.locations

        ]

        distance_matrix = (
            compute_distance_matrix(
                coordinates
            )
        )

        # -------------------------
        # Naive
        # -------------------------

        # -------------------------
        # Nearest Neighbor
        # -------------------------
        naive_route = naive(distance_matrix)

        naive_distance = calculate_route_distance(naive_route, distance_matrix)

        nn_route = nearest_neighbor(
            distance_matrix
        )

        nn_distance = calculate_route_distance(
            nn_route,
            distance_matrix
        )

        # -------------------------
        # 2-Opt
        # -------------------------

        two_opt_route = two_opt(
            nn_route,
            distance_matrix
        )

        two_opt_distance = calculate_route_distance(
            two_opt_route,
            distance_matrix
        )

        # -------------------------
        # OR-Tools
        # -------------------------

        ortools_route, ortools_distance = solve_tsp(
            distance_matrix
        )

        comparison_df = pd.DataFrame(
            {
                "Algorithm": [
                    "Naive Approach",
                    "Nearest Neighbor",
                    "2-Opt",
                    "OR-Tools",
                ],
                "Distance (km)": [
                    round(naive_distance / 1000, 2),
                    round(nn_distance / 1000, 2),
                    round(two_opt_distance / 1000, 2),
                    round(ortools_distance / 1000, 2),
                ],
            }
        )

        st.subheader(
            "Algorithm Comparison"
        )

        st.dataframe(
            comparison_df,
            use_container_width=True,
        )

        improvement = (
            (nn_distance - two_opt_distance)
            / nn_distance
        ) * 100

        gap_to_optimal = (
            (two_opt_distance - ortools_distance)
            / ortools_distance
        ) * 100

        st.metric(
            "2-Opt Improvement",
            f"{improvement:.2f}%"
        )

        st.metric(
            "Gap From OR-Tools",
            f"{gap_to_optimal:.2f}%"
        )

        # Route Table

        route_table = (
            generate_route_table(
                ortools_route,
                names,
                distance_matrix,
            )
        )

        df = pd.DataFrame(
            route_table,
            columns=[
                "From",
                "To",
                "Distance (km)",
                "Cumulative (km)",
            ],
        )

        st.subheader(
            "Optimized Route"
        )

        for step, index in enumerate(
            ortools_route
        ):

            st.write(
                f"{step + 1}. "
                f"{names[index]}"
            )

        st.success(
            f"Total Distance: "
            f"{round(ortools_distance / 1000, 2)} km"
        )

        st.subheader(
            "Route Table"
        )

        st.dataframe(
            df,
            use_container_width=True,
        )

        # -------------------------
        # Generate Map
        # -------------------------

        map_html = plot_route_on_map(
            ortools_route,
            coordinates,
            names,
        )

        table_html = generate_html_table(
            route_table,
            ortools_distance / 1000,
        )

        complete_html = (
            create_complete_html(
                map_html,
                table_html,
            )
        )

        with open(
            "optimized_route_map.html",
            "w",
            encoding="utf-8",
        ) as f:

            f.write(
                complete_html
            )

        st.success(
            "Generated optimized_route_map.html"
        )