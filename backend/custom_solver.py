def naive(distance_matrix):
    n = len(distance_matrix)

    naive_route = [i for i in range(n)]
    naive_route.append(0)
    return naive_route

def nearest_neighbor(distance_matrix):

    n = len(distance_matrix)

    visited = [False] * n

    route = [0]

    visited[0] = True

    current = 0

    while len(route) < n:

        nearest_city = None
        nearest_distance = float("inf")

        for city in range(n):

            if not visited[city]:

                distance = distance_matrix[current][city]

                if distance < nearest_distance:
                    nearest_distance = distance
                    nearest_city = city

        route.append(nearest_city)

        visited[nearest_city] = True

        current = nearest_city

    route.append(0)

    return route

def two_opt(route, distance_matrix):

    best_route = route[:]
    improved = True

    while improved:

        improved = False

        best_distance = calculate_route_distance(
            best_route,
            distance_matrix
        )

        for i in range(1, len(best_route) - 2):

            for j in range(i + 1, len(best_route) - 1):

                if j - i == 1:
                    continue

                new_route = best_route[:]

                new_route[i:j] = reversed(
                    best_route[i:j]
                )

                new_distance = calculate_route_distance(
                    new_route,
                    distance_matrix
                )

                if new_distance < best_distance:

                    best_route = new_route
                    best_distance = new_distance
                    improved = True

    return best_route

def calculate_route_distance(route, distance_matrix):

    total_distance = 0

    for i in range(len(route) - 1):

        total_distance += distance_matrix[
            route[i]
        ][
            route[i + 1]
        ]

    return total_distance