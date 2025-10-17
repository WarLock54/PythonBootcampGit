# System Snapshot Tool (snapshot)

A simple command-line tool to monitor your system's resources (Tasks, CPU, Memory, Swap) and create periodic snapshots. The output is displayed in the console and saved to a JSON file.

## Description

This tool uses the `psutil` library to gather system information. It can be configured to run at specific intervals for a certain number of times, saving the output to a file you specify.

## Installation

1.  Clone or download this repository.
2.  Navigate to the root directory of the project (the `snapshot-util` folder).
3.  Install the package using pip. It's recommended to do this in a virtual environment.

    ```bash
    pip install .
    ```
    
    Or for an editable installation:
    
    ```bash
    pip install -e .
    ```

## Usage

Once installed, the `snapshot` command will be available in your terminal.

### Basic Usage

To run with default settings (30s interval, 20 snapshots, output to `snapshot.json`):

```bash
snapshot