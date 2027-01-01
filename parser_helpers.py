from classes import Hub, Connection

def parse_hub(hub_data: str) -> Hub:
    hub_metadata = {
        "zone": "normal",
        "color": "none",
        "max_drones": 1
    }
    splitted_hub_data = hub_data.split(maxsplit=3)
    name = splitted_hub_data[0]
    try:
        x = int(splitted_hub_data[1])
        y = int(splitted_hub_data[2])
        my_coordinates = (x, y)
    except ValueError:
        print("Error: coordinates must be numbers")
        sys.exit(0)
    if len(splitted_hub_data) > 3:
        metadata = splitted_hub_data[3]
        metadata = metadata.strip("[]")
        metadata = metadata.split()
        valid_hub_keys = ["zone", "color", "max_drones"]
        for data in metadata:
            key, value = data.split("=", 1)
            if key not in valid_hub_keys:
                print("Error : invalid key")
                sys.exit(1)
            if key == "max_drones":
                try:
                    max_drones = int(value)
                    hub_metadata["max_drones"] = max_drones
                except ValueError:
                    print("Error: max_drones must be a number")
                    sys.exit(0)
                if max_drones <= 0:
                    print("Error: max_drones must be a positive number")
            if key == "color":
                hub_metadata["color"] = value
            valid_zones = ["normal", "blocked", "restricted", "priority"]
            if key == "zone":
                 if value not in valid_zones:
                    print("Error: invalid zone type")
                    sys.exit(0)                
                 hub_metadata["zone"] = value
    return Hub(
        name,
        my_coordinates,
        hub_metadata["color"],
        hub_metadata["zone"],
        hub_metadata["max_drones"]
    )

def parse_connection(connection_data: str) -> Connection:
    connection_metadata = {
        "source": "none",
        "destination": "none",
        "max_link_capacity": 1
    }
    splitted_connection_data = connection_data.split()
    connection_metadata["source"], connection_metadata["destination"] = splitted_connection_data[0].split("-", 1)
    if len(splitted_connection_data) > 1:
        metadata = splitted_connection_data[1]
        metadata = metadata.strip("[]")
        key, value = metadata.split("=", 1)
        if key == "max_link_capacity":
            try:
                max_link_capacity = int(value)
                connection_metadata["max_link_capacity"] = max_link_capacity
            except ValueError:
                print("Error: max_link_capacity must be a number")
                sys.exit(0)
            if max_link_capacity <= 0:
                print("Error: max_link_capacity must be a positive number")
    return Connection(
        connection_metadata["source"],
        connection_metadata["destination"],
        connection_metadata["max_link_capacity"]
    )