from classes import Hub, Connection

def parse_map_stage1(file_path) -> dict:	   
    valid_keys = ["nb_drones", "start_hub", "end_hub", "hub", "connection"]
    try:
        with open(file_path, "r") as f:
            map_dict = {
                "nb_drones": None,
                "start_hub": None,
                "end_hub": None,
                "hubs": [],
                "connections": []
              }
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                if ":" not in line:
                    print("Error: invalid format")
                    sys.exit(0)
                key, value = line.split(":", 1)
                key = key.strip()
                value = value.strip()
                if key not in valid_keys:
                    print("Error : invalid key")
                    sys.exit(1)
                if key in map_dict and map_dict[key] is not None:
                    print("Error: duplicated key")
                    sys.exit(1)
                if key in valid_keys[:3]:
                    map_dict[key] = value
                elif key == "hub":
                    map_dict["hubs"].append(value)
                elif key == "connection":
                    map_dict["connections"].append(value)
    except FileNotFoundError:
        print("Error: file not found")
    return map_dict


def parse_map_stage2(map_dict) -> dict:
    if "nb_drones" in map_dict:
        try:
            nb_drones = int(map_dict["nb_drones"])
            map_dict["nb_drones"] = nb_drones
        except ValueError:
            print("Error: nb_drones must be a number")
            sys.exit(0)
        if nb_drones <= 0:
            print("Error: nb_drones must be a positive number")
    if "start_hub" in map_dict:
         map_dict["start_hub"] = parse_hub(map_dict["start_hub"])
    if "end_hub" in map_dict:
         map_dict["end_hub"] = parse_hub(map_dict["end_hub"])
    parsed_hubs = []
    for hub in map_dict["hubs"]:
        parsed_hubs.append(parse_hub(hub))
    map_dict["hubs"] = parsed_hubs
    parsed_connections = []
    for connection in map_dict["connections"]:
        parsed_connections.append(parse_connection(connection))
    map_dict["connections"] = parsed_connections
