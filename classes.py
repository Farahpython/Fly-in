class Graph:
    def __init__(self, hubs, connections) -> None:
        self.hubs: dict = hubs
        self.connections: list = connections

class Hub:
    def __init__(self, name, coordinates, color, zone_type, max_drones) -> None:
        self.name = name
        self.coordinates = coordinates
        self.color = color
        self.zone_type = zone_type
        self.max_drones = max_drones
    def get_movement_cost(self) -> int | None:
        if self.zone_type == "normal":
            return 1
        elif self.zone_type == "restricted":
            return 2
        elif self.zone_type == "priority":
            return 1
        else:
            return None

class Connection:
    def __init__(self, source, destination, max_link_capacity) -> None:
        self.source = source
        self.destination = destination
        self.max_link_capacity = max_link_capacity 
