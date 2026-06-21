from ortools.constraint_solver import pywrapcp
from ortools.constraint_solver import routing_enums_pb2


def solve_tsp(distance_matrix):
    """
    Solves the Traveling Salesman Problem (TSP)
    and returns the optimal route.

    Example return:
    [0, 3, 1, 2, 4, 0]
    """

    data = {
        "distance_matrix": distance_matrix,
        "num_vehicles": 1,
        "depot": 0,
    }

    # Create Routing Index Manager
    manager = pywrapcp.RoutingIndexManager(
        len(data["distance_matrix"]),
        data["num_vehicles"],
        data["depot"],
    )

    # Create Routing Model
    routing = pywrapcp.RoutingModel(manager)

    # Distance callback
    def distance_callback(from_index, to_index):
        from_node = manager.IndexToNode(from_index)
        to_node = manager.IndexToNode(to_index)

        return data["distance_matrix"][from_node][to_node]

    transit_callback_index = routing.RegisterTransitCallback(
        distance_callback
    )

    # Set arc cost
    routing.SetArcCostEvaluatorOfAllVehicles(
        transit_callback_index
    )

    # Search parameters
    search_parameters = (
        pywrapcp.DefaultRoutingSearchParameters()
    )

    search_parameters.first_solution_strategy = (
        routing_enums_pb2.FirstSolutionStrategy.PATH_CHEAPEST_ARC
    )

    search_parameters.local_search_metaheuristic = (
        routing_enums_pb2.LocalSearchMetaheuristic.GUIDED_LOCAL_SEARCH
    )

    search_parameters.time_limit.seconds = 5

    # Solve
    solution = routing.SolveWithParameters(
        search_parameters
    )

    if not solution:
        return None

    # Extract route
    index = routing.Start(0)
    
    route = []
    route_distance = 0

    while not routing.IsEnd(index):

        route.append(
            manager.IndexToNode(index)
        )

        previous_index = index

        index = solution.Value(
            routing.NextVar(index)
        )

        route_distance += routing.GetArcCostForVehicle(
            previous_index,
            index,
            0
        )

    route.append(
        manager.IndexToNode(index)
    )

    return route, route_distance