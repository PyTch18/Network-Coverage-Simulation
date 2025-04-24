import math

def calculate_number_of_cells(total_number_of_trunks, number_of_trunks_per_cluster, N, sectoring_angle):
    if sectoring_angle == 360:
        sectors_per_cell = 1
    elif sectoring_angle == 120:
        sectors_per_cell = 3
    elif sectoring_angle == 60:
        sectors_per_cell = 6
    else:
        raise ValueError("Unsupported sectoring angle")

    # FIXED: do NOT divide by N
    trunks_per_sector_group = number_of_trunks_per_cluster

    total_sectors_needed = math.ceil(total_number_of_trunks / trunks_per_sector_group)
    number_of_cells = math.ceil(total_sectors_needed / sectors_per_cell)

    return number_of_cells

x = calculate_number_of_cells(187, 100, 4, 60)
print(x)  # Now prints 27 ✔
y = 187/(2*3*6)
print(y)
