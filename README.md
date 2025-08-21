# 📡 gNMI and CLI Data Comparison Tool

This project is a Python-based tool for verifying data accuracy between gNMI telemetry data and CLI command outputs for network device configurations and operational states.

## 📝 Project Description

The tool aims to develop a Python-based solution for verifying data accuracy between gNMI telemetry data and CLI command outputs for network device configurations and operational states. The tool is implemented using Python functions to ensure modularity and maintainability.

### ✨ Functional Requirements

1.  **gNMI Query Execution**:

    - Use a provided gNMI path to retrieve the output in a structured format (e.g., JSON) from pre-collected data.

2.  **CLI Command Mapping**:

    - Map the gNMI path to a corresponding CLI command's pre-collected output.

3.  **Data Comparison**:

    - Compare the output from gNMI queries with CLI command outputs.
    - The tool identifies:
      - Values present in gNMI output but missing or differing in CLI output.
      - Fields in gNMI output that are populated but should match empty/null CLI fields or vice versa.

4.  **Report Generation**:
    - Generate a discrepancy report summarizing the findings.

## 🚀 How to Run

1.  Make sure you have Python installed.
2.  The project uses data from the `gnmi_data` and `cli_data` directories.
3.  Run the `main.py` script from your terminal:
    ```bash
    python main.py
    ```
4.  When prompted, enter a gNMI path to start the comparison.

### 🧪 Example gNMI paths to test:

- `/interfaces/interface[name=eth0]/state/counters`
- `/system/memory/state`
- `/interfaces/interface[name=eth1]/state/counters`
- `/system/cpu/state/usage`
- `/routing/protocols/protocol[ospf]/ospf/state`
- `/interfaces/interface[name=eth0]/state`
- `/bgp/neighbors/neighbor[neighbor_address=10.0.0.1]/state`
- `/system/cpu/state`
- `/ospf/areas/area[id=0.0.0.0]/state`
- `/system/disk/state`

## 👨‍💻 Author

- HasanQarmash
