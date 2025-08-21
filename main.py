import json
import os

# Function to load gNMI data from files
def gnmi_query(path, gnmi_output_file):
    # Map gNMI paths to file names
    gnmi_mapping = {
        "/interfaces/interface[name=eth0]/state/oper-status": "gnmi_data/eth0_oper_status.json",
        "/interfaces/interface[name=eth0]/state/admin-status": "gnmi_data/eth0_admin_status.json",
        "/interfaces/interface[name=eth0]/state/speed": "gnmi_data/eth0_speed.json",
        "/system/memory/state/used": "gnmi_data/memory_used.json",
        "/system/cpu/state/utilization": "gnmi_data/cpu_utilization.json",
        "/system/storage/state/used": "gnmi_data/storage_used.json",
        "/system/disk/state": "gnmi_data/disk_state.json",
        "/interfaces/interface[name=eth0]/state/counters": "gnmi_data/eth0_counters.json",
        "/system/memory/state": "gnmi_data/memory_state.json",
        "/interfaces/interface[name=eth1]/state/counters": "gnmi_data/eth1_counters.json",
        "/system/cpu/state/usage": "gnmi_data/cpu_usage.json",
        "/routing/protocols/protocol[ospf]/ospf/state": "gnmi_data/ospf_state.json",
        "/interfaces/interface[name=eth0]/state": "gnmi_data/eth0_state.json",
        "/bgp/neighbors/neighbor[neighbor_address=10.0.0.1]/state": "gnmi_data/bgp_neighbor_state.json",
        "/ospf/areas/area[id=0.0.0.0]/state": "gnmi_data/ospf_area_state.json",
        "/system/cpu/state": "gnmi_data/cpu_state.json",
    }
    gnmi_file = gnmi_mapping.get(path)
    if not gnmi_file:
        print("No gNMI file available for the given path.")
        return None

    with open(gnmi_file, "r") as source:
        data = json.load(source)
        with open(gnmi_output_file, "w") as target:
            json.dump(data, target, indent=4)
    return data

# Function to load CLI data from multiple files
def cli_query(path, cli_output_file):
    cli_mapping = {
        "/interfaces/interface[name=eth0]/state/oper-status": ["cli_data/eth0_oper_status.txt"],
        "/interfaces/interface[name=eth0]/state/admin-status": ["cli_data/eth0_admin_status.txt"],
        "/interfaces/interface[name=eth0]/state/speed": ["cli_data/eth0State_speed.txt"],
        "/system/memory/state/used": ["cli_data/memory_used.txt"],
        "/system/cpu/state/utilization": ["cli_data/cpu_utilization.txt"],
        "/system/storage/state/used": ["cli_data/storage_used.txt"],
        "/system/disk/state": ["cli_data/disk_space.txt", "cli_data/disk_health.txt"],
        "/interfaces/interface[name=eth0]/state/counters": ["cli_data/eth0_counters.txt"],
        "/system/memory/state": ["cli_data/memory.txt"],
        "/interfaces/interface[name=eth1]/state/counters": ["cli_data/eth1_counters.txt"],
        "/system/cpu/state/usage": ["cli_data/cpu.txt"],
        "/routing/protocols/protocol[ospf]/ospf/state": ["cli_data/ospf_status.txt"],
        "/interfaces/interface[name=eth0]/state": [
            "cli_data/eth0_status.txt", "cli_data/eth0_mac_address.txt",
            "cli_data/eth0_mtu.txt", "cli_data/eth0_speed.txt"
        ],
        "/bgp/neighbors/neighbor[neighbor_address=10.0.0.1]/state": [
            "cli_data/bgp_neighbors.txt", "cli_data/bgp_neighbors_received_routes.txt",
            "cli_data/bgp_neighbors_advertised_routes.txt"
        ],
        "/ospf/areas/area[id=0.0.0.0]/state": ["cli_data/ospf_area.txt", "cli_data/ospf_neighbors.txt"],
        "/system/cpu/state": [
            "cli_data/cpu_usage.txt", "cli_data/cpu_user.txt",
            "cli_data/cpu_system.txt", "cli_data/cpu_idle.txt"
        ],
    }

    cli_files = cli_mapping.get(path)
    if not cli_files:
        print("No CLI files available for the given path.")
        return None

    cli_data = {}
    with open(cli_output_file, "w") as output:
        for cli_file in cli_files:
            output.write(f"\nCommand: {os.path.basename(cli_file).split('.')[0]}\n")
            with open(cli_file, "r") as source:
                file_data = source.read()
                output.write(file_data)
                for line in file_data.splitlines():
                    if ": " in line:
                        key, value = line.split(": ", 1)
                        cli_data[key.strip()] = value.strip()
    return cli_data

# Function to compare gNMI and CLI outputs
def compare_outputs(gnmi_data, cli_data):
    print("\nComparison:")
    gnmi_keys = set(gnmi_data.keys())
    cli_keys = set(cli_data.keys())

    # Keys present in gNMI but not in CLI
    for key in gnmi_keys - cli_keys:
        print(f"{key}: Present in gNMI but missing in CLI.")

    # Keys present in CLI but not in gNMI
    for key in cli_keys - gnmi_keys:
        print(f"{key}: Present in CLI but missing in gNMI.")

    # Compare keys present in both
    for key in gnmi_keys & cli_keys:
        g_value = str(gnmi_data[key])
        c_value = cli_data[key]
        if g_value != c_value:
            print(f"{key}: gNMI value = {g_value}, CLI value = {c_value} (Mismatch)")
        else:
            print(f"{key}: Match")

# Main workflow
if __name__ == "__main__":
    gnmi_path = input("Enter gNMI Path: ")
    gnmi_output = "gnmi_output.json"
    cli_output = "cli_output.txt"

    print("\nLoading gNMI data...")
    gnmi_data = gnmi_query(gnmi_path, gnmi_output)
    if gnmi_data:
        print("\ngNMI Output:")
        print(json.dumps(gnmi_data, indent=4))

    print("\nLoading CLI data...")
    cli_data = cli_query(gnmi_path, cli_output)
    if cli_data:
        print("\nCLI Output:")
        for key, value in cli_data.items():
            print(f"{key}: {value}")

    if gnmi_data and cli_data:
        compare_outputs(gnmi_data, cli_data)
