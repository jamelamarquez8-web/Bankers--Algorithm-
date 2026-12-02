# Banker's Algorithm — PT101 Project

A Python implementation of the Banker's Algorithm for operating systems. This project demonstrates deadlock avoidance by checking whether a resource-allocation state is safe before granting additional resource requests.

## Features
- Enter the number of processes and resource types.
- Enter Allocation, Maximum, and Available resource values.
- Calculate the Need Matrix (Maximum − Allocation).
- Run the safety algorithm and display a safe sequence.
- Detect unsafe states.
- Evaluate additional resource requests before granting them.

## Run the program
Install Python 3, then run:

```bash
python bankers_algorithm.py
```

## Sample test data
Processes: 5  
Resource types: 3

**Allocation**
```
0 1 0
2 0 0
3 0 2
2 1 1
0 0 2
```

**Maximum**
```
7 5 3
3 2 2
9 0 2
2 2 2
4 3 3
```

**Available**
```
3 3 2
```

Expected safe sequence: `P1 → P3 → P4 → P0 → P2`.

## Website
The repository homepage is `index.html`. Enable GitHub Pages from **Settings → Pages**, choose **Deploy from a branch**, then select **main** and **/(root)**.

Course: PT101 · Topic: Operating Systems
