# Assignment 4 – I/O Resource Manager and Deadlock Detection Simulator

## Requirements
- Python 3.x (no external libraries needed)

## Files
- `deadlock_simulator.py` – main source file
- `README.md` – this file
- `report.pdf` – written analysis

## How to Run

1. Make sure Python 3 is installed:
   ```
   python --version
   ```

2. Run the simulator:
   ```
   python deadlock_simulator.py
   ```

## What It Does

The program sets up four I/O devices (bluray, usb, printer, scanner) and simulates three processes (P1, P2, P3) requesting and releasing them. It maintains a Resource Allocation Graph and runs a cycle-detection algorithm after every blocked request to check for deadlock.

## Expected Output

The terminal will print each request and release event, whether it was granted or blocked, and a deadlock warning with the cycle if one is detected. A deadlock between P1, P2, and P3 is triggered near the end of the simulation, followed by a manual release to resolve it.

## Customization

To simulate different scenarios, modify the `run_simulation()` function at the bottom of `deadlock_simulator.py`. Use:
- `manager.add_resource("name")` to register a device
- `manager.request("process", "resource")` to simulate a request
- `manager.release("process", "resource")` to simulate a release
- `manager.status()` to print the current allocation state
