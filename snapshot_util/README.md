# System Snapshot Tool (snapshot)

A command-line tool to monitor system resources (Tasks, CPU, Memory, Swap) and create periodic snapshots.

## Installation

1.  Navigate to the root directory (`snapshot_util`).
2.  Install the package using pip:

    ```bash
    pip install .
    ```

## Usage

Run the tool with custom parameters:

```bash
snapshot -i 5 -n 10 -f my_log.json