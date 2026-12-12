# Network Coverage Simulation

A cellular network planning tool for NETW 601 (Transmission and Switching). Given an area and its traffic, it works out the smallest number of cells needed to cover it, and which sectoring (60°, 120° or 180°) to use. There's a Python version and a MATLAB version.

## Inputs

The program asks for:

1. The length and width of the area, in meters
2. User density, in users per km²
3. The minimum carrier-to-interference ratio
4. Traffic per user, in Erlang
5. Trunk (channel) bandwidth, in MHz
6. Total bandwidth, in MHz
7. Target blocking probability

## How it works

1. For each valid reuse factor N (where N = u² + v² + uv), it lays out the hexagonal cell grid and counts the co-channel interferers each sector can see.
2. It works out the C/I for every mix of reuse factor and sectoring, and keeps only the mixes that meet the minimum C/I.
3. It splits the trunks between the cells in a cluster and the sectors in a cell.
4. It uses an inverse Erlang B calculation to find how much traffic each sector can carry at the target blocking probability.
5. It divides the total traffic by that to get the number of cells, and prints the option that needs the fewest.

## Running it

**Python**

```
pip install numpy scipy matplotlib
python PYTHON_VERSION.py
```

The script also plots the hexagon layout for each reuse factor it checks.

**MATLAB**

Open `MATLAB_VERSION_FIXED.m` and call `minN(length, width, userDensity, minC2I, userErlang, trunkBW, totalBW, pBlocking)`. `MATLAB_VERSION.m` is the older version, kept for reference.

## Files

| File | What it is |
| --- | --- |
| `PYTHON_VERSION.py` | Python version (also zipped in `PYTHON_VERSION.zip`) |
| `MATLAB_VERSION_FIXED.m` | MATLAB version with fixes |
| `MATLAB_VERSION.m` | First MATLAB version |
| `Network_Coverage_Report_PYTHON.pdf`, `Network_Coverage_Report_MATLAB.pdf` | Reports for each version |
| `Fractional_Frequency_Reuse.pdf` | Part b: how fractional frequency reuse can cut the number of cells |
| `Test_cases.pdf` | Test inputs and results |
| `Description.pdf` | The project brief |
| `Links used for verification.txt` | References I used to check the Erlang B results |
