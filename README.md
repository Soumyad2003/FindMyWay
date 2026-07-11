# Route Optimizer using OR-Tools, 2-Opt, and OSRM

## Overview

This project is an interactive route optimization system that solves the Traveling Salesman Problem (TSP) for a set of user-defined locations.

Users can enter locations by name through a Streamlit interface. The application converts the locations into geographic coordinates, calculates real-world road distances using the OSRM Table API, and compares multiple route optimization approaches:

- Nearest Neighbor (Greedy Heuristic)
- 2-Opt (Local Search Optimization)
- Google OR-Tools (Near-Optimal Solution)

The optimized route is displayed along with route statistics and an interactive Folium map.

---
Demo: https://findmyway.streamlit.app/

---

# Problem Statement

Given a set of delivery locations:

- Visit every location exactly once
- Return to the starting location
- Minimize total travel distance

This is a classic Traveling Salesman Problem (TSP).

---

# Features

## User Interface

- Built using Streamlit
- Add locations using place names
- Remove locations
- View optimized route
- Compare optimization algorithms
- Generate interactive route maps

## Optimization Algorithms

### 1. Nearest Neighbor

Greedy heuristic.

Starts from the depot and repeatedly visits the nearest unvisited location.

Advantages:

- Fast
- Easy to implement

Disadvantages:

- Often produces suboptimal routes

### 2. 2-Opt

Local search improvement algorithm.

Starts with the Nearest Neighbor route and repeatedly swaps route segments to reduce total distance.

Advantages:

- Significantly improves route quality
- Easy to understand

Disadvantages:

- Not guaranteed optimal

### 3. Google OR-Tools

Industrial-grade optimization library developed by Google.

Advantages:

- Produces near-optimal or optimal solutions
- Highly scalable

Disadvantages:

- More computationally expensive

---

# Why OSRM Instead of Geodesic Distance?

Initially, distances were calculated using GeoPy:

```python
distance = geodesic(point_a, point_b).kilometers
```

This computes straight-line distance.

Example:

Hebbal → Indiranagar

Straight-line distance:

8.5 km

Actual driving distance:

12.7 km

To improve realism, the project uses the OSRM Table API.

Benefits:

- Uses actual road network
- More realistic routing
- Better comparison between optimization algorithms

---

# Tech Stack

## Backend

Python

## Optimization

Google OR-Tools

## Distance Matrix

OSRM Table API

## Mapping

Folium

## Geocoding

GeoPy Nominatim

## User Interface

Streamlit

## Data Handling

Pandas

---

# Project Structure

```text
route-optimizer/
│
├── streamlit_app.py
│
├── backend/
│   ├── distance_matrix.py
│   ├── custom_solver.py
│   └── tsp_solver.py
│
├── optimized_route_map.html
│
├── requirements.txt
│
└── README.md
```

---

# File Descriptions

## streamlit_app.py

Main user interface.

Responsibilities:

- Accept user locations
- Convert names to coordinates
- Generate distance matrix
- Run optimization algorithms
- Display results
- Generate route map

---

## distance_matrix.py

Creates the road-distance matrix using OSRM.

Responsibilities:

- Send coordinates to OSRM Table API
- Retrieve pairwise driving distances
- Return matrix in meters

Example:

```python
[
    [0, 3200, 4500],
    [3200, 0, 2800],
    [4500, 2800, 0]
]
```

---

## custom_solver.py

Contains custom optimization algorithms.

Functions:

### nearest_neighbor()

Generates an initial route.

### two_opt()

Improves the route using 2-Opt swaps.

### calculate_route_distance()

Calculates total route distance.

---

## tsp_solver.py

Contains OR-Tools implementation.

Responsibilities:

- Build routing model
- Register distance callback
- Configure search strategy
- Extract optimal route

---

# Optimization Workflow

```text
User Locations
      ↓
Geocoding
      ↓
Coordinates
      ↓
OSRM Table API
      ↓
Distance Matrix
      ↓
Nearest Neighbor
      ↓
2-Opt
      ↓
OR-Tools
      ↓
Comparison
      ↓
Folium Map
```

---

# Distance Matrix Generation

Coordinates are sent to OSRM:

```text
lat1,lng1
lat2,lng2
lat3,lng3
```

OSRM returns:

```python
[
    [0, 4500, 7800],
    [4200, 0, 2900],
    [7600, 3100, 0]
]
```

Values are in meters.

---

# Route Comparison

The application compares:

| Algorithm        | Purpose             |
| ---------------- | ------------------- |
| Nearest Neighbor | Baseline            |
| 2-Opt            | Custom optimization |
| OR-Tools         | Benchmark           |

Example:

| Algorithm        | Distance |
| ---------------- | -------- |
| Nearest Neighbor | 42.3 km  |
| 2-Opt            | 35.7 km  |
| OR-Tools         | 34.9 km  |

Improvement:

```text
2-Opt Improvement = 15.6%

Gap to OR-Tools = 2.3%
```

---

# Interactive Map

Generated using Folium.

Features:

- Numbered stop markers
- Route polyline
- Interactive zoom and pan
- Popup stop names

Output file:

```text
optimized_route_map.html
```

---

# Installation

Clone the repository:

```bash
git clone <repository-url>
cd route-optimizer
```

Create virtual environment:

```bash
python -m venv venv
```

Activate:

Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Running the Project

Start Streamlit:

```bash
streamlit run streamlit_app.py
```

Open:

```text
http://localhost:8501
```

---

# Example Input

```text
Hebbal Bangalore
Yeshwantpur Bangalore
Indiranagar Bangalore
Sarjapura Bangalore
KR Puram Bangalore
```

---

# Future Enhancements

## 1. Travel Time Optimization

Current:

```text
Minimize distance
```

Future:

```text
Minimize travel time
```

Using:

```text
OSRM duration matrix
```

---

## 2. Vehicle Routing Problem (VRP)

Current:

```text
1 Vehicle
```

Future:

```text
Multiple Vehicles
```

Use OR-Tools VRP.

---

## 3. Capacity Constraints

Example:

```text
Vehicle Capacity = 100 kg
```

Add:

```text
Demand at each stop
```

---

## 4. Delivery Time Windows

Example:

```text
Customer A:
9 AM – 11 AM
```

Implement OR-Tools Time Windows.

---

## 5. Real-Time Traffic

Integrate:

- Google Distance Matrix API
- Mapbox Directions API
- HERE Routing API

---

## 6. Route Export

Export:

- CSV
- Excel
- PDF

---

## 7. Database Integration

Store:

- Routes
- Delivery history
- User data

Using:

- PostgreSQL
- MongoDB

---

## 8. Deployment

Deploy:

### Streamlit Cloud

or

### AWS EC2

or

### Docker Container

---

# Learning Outcomes

This project demonstrates:

- Graph Algorithms
- Traveling Salesman Problem
- Greedy Heuristics
- Local Search Optimization
- Operations Research
- OR-Tools
- Geospatial Computing
- API Integration
- Streamlit Application Development
- Interactive Mapping
- Route Planning Systems
