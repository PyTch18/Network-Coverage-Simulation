import math
from scipy.optimize import brentq
from scipy.special import gammaln
import matplotlib.pyplot as plt
import numpy as np

def area_input ():
    """
    Prompt the user for the length and width of a rectangle and return them as a tuple.
    """
    try:
        length = float(input("Enter the length in meters: "))
        width = float(input("Enter the width in meters: "))
        return length*width
    except ValueError:
        print("Invalid input. Please enter numeric values.")
        return area_input()  # Retry if input is invalid

def user_density_input():
    """
    Prompt the user for the density of the material and return it.
    """
    try:
        density = float(input("Enter the density in user/km^2: "))
        return density
    except ValueError:
        print("Invalid input. Please enter a numeric value.")
        return user_density_input()  # Retry if input is invalid

def min_carrier_to_interference_ratio_input():
    """
    Prompt the user for the minimum signal-to-noise ratio and return it.
    """
    try:
        min_cir = float(input("Enter the minimum carrier-to-interference ratio: "))
        return min_cir
    except ValueError:
        print("Invalid input. Please enter a numeric value.")
        return min_carrier_to_interference_ratio_input()  # Retry if input is invalid

def erlang_per_user_input():
    """
    Prompt the user for the Erlang per user and return it.
    """
    try:
        erlang_per_user = float(input("Enter the Erlang per user: "))
        return erlang_per_user
    except ValueError:
        print("Invalid input. Please enter a numeric value.")
        return erlang_per_user_input()  # Retry if input is invalid

def trunk_bandwidth_input():
    """
    Prompt the user for the trunk bandwidth and return it.
    """
    try:
        trunk_bandwidth = float(input("Enter the trunk bandwidth in MHz: "))
        return trunk_bandwidth
    except ValueError:
        print("Invalid input. Please enter a numeric value.")
        return trunk_bandwidth_input()  # Retry if input is invalid

def total_bandwidth_input():
    """
    Prompt the user for the total bandwidth and return it.
    """
    try:
        total_bandwidth = float(input("Enter the total bandwidth in MHz: "))
        return total_bandwidth
    except ValueError:
        print("Invalid input. Please enter a numeric value.")
        return total_bandwidth_input()  # Retry if input is invalid

def block_probability_input():
    """
    Prompt the user for the block probability and return it.
    """
    try:
        block_probability = float(input("Enter the block probability: "))
        return block_probability
    except ValueError:
        print("Invalid input. Please enter a numeric value.")
        return block_probability_input()  # Retry if input is invalid


def erlang_b_0(e, m):
    """
    Calculate the Erlang B blocking probability using a more efficient method.
    e: Total traffic intensity in Erlangs
    m: Number of servers (or trunks)
    """
    # Using log-gamma function to avoid overflow for large numbers
    numerator = gammaln(m + 1) - gammaln(m + e + 1)
    denominator = gammaln(e + 1) - gammaln(e + m + 1)

    return math.exp(numerator - denominator)

def erlang_b_1(e, n):
    """
    Calculate the blocking probability using the Erlang B formula.
    e: Total traffic intensity in Erlang
    n: Number of servers (or trunks)
    """
    numerator = (e ** n) / math.factorial(n)
    denominator = sum((e ** k) / math.factorial(k) for k in range(n + 1))
    return numerator / denominator


def erlang_b_2(A, m):
    """
    Calculate Erlang B blocking probability.

    Parameters:
    A (float): offered traffic in Erlangs
    m (int): number of servers/channels

    Returns:
    float: blocking probability
    """
    B = 1.0
    for k in range(1, m + 1):
        B = (A * B) / (k + A * B)
    return B

def inverse_erlang_b(C, B_target):
    """Returns the offered traffic A (in Erlangs) that gives blocking B_target for C trunks."""
    if not (0 < B_target < 1):
        raise ValueError("Blocking probability must be between 0 and 1.")

    def f(A):
        return erlang_b_2(A, C) - B_target

    # Set a safe search interval
    A_min, A_max = 0.001, 500.0

    A_solution = brentq(f, A_min, A_max)
    return float(A_solution)


def hexagon(center_x, center_y, size):
    """Return coordinates for a hexagon centered at (x, y) with given size."""
    angles = np.linspace(0, 2 * np.pi, 7)
    x = center_x + size * np.cos(angles)
    y = center_y + size * np.sin(angles)
    return x, y


def plot_sector(center_x, center_y, radius, start_angle, sector_angle, color, alpha=0.3):
    """Plot a sector (pie slice) at center with start angle and sector width."""
    angles = np.radians(np.linspace(start_angle, start_angle + sector_angle, 30))
    x = [center_x] + list(center_x + radius * np.cos(angles))
    y = [center_y] + list(center_y + radius * np.sin(angles))
    plt.fill(x, y, color=color, alpha=alpha)


def count_interferers_and_plot(sectoring_angle):
    num_sectors = int(360 / sectoring_angle)

    # Hexagon centers (neighboring cells) at angles 0°, 60°, ... 300°
    radius = 1.5
    cell_angles = [0, 60, 120, 180, 240, 300]

    plt.figure(figsize=(10, 10))
    ax = plt.gca()
    ax.set_aspect('equal')

    # Plot central reference hexagon
    ref_x, ref_y = hexagon(0, 0, 1)
    plt.plot(ref_x, ref_y, 'k')
    plot_sector(0, 0, 1, 0, sectoring_angle, 'blue', 0.3)
    plt.text(0, 0, "Ref", ha='center', va='center', fontsize=12)

    interferers = 0

    for angle_deg in cell_angles:
        angle_rad = math.radians(angle_deg)
        cx = radius * math.cos(angle_rad)
        cy = radius * math.sin(angle_rad)

        # Plot neighboring hexagon
        hx, hy = hexagon(cx, cy, 1)
        plt.plot(hx, hy, 'k')

        pointing_angle = (angle_deg + 180) % 360  # angle back toward center

        interfered = False

        for k in range(num_sectors):
            sector_start = angle_deg + k * sectoring_angle
            sector_start %= 360
            sector_end = (sector_start + sectoring_angle) % 360

            # Check if pointing angle falls inside this sector
            if sector_start < sector_end:
                inside = sector_start <= pointing_angle <= sector_end
            else:
                # Sector wraps around 360
                inside = pointing_angle >= sector_start or pointing_angle <= sector_end

            if inside:
                # Highlight interfering sector
                plot_sector(cx, cy, 1, sector_start, sectoring_angle, 'red', 0.4)
                interferers += 1
                interfered = True
                plt.text(cx, cy, f"INT", ha='center', va='center', fontsize=10, color='red')
                break
        if not interfered:
            plt.text(cx, cy, f"OK", ha='center', va='center', fontsize=10, color='green')

    plt.xlim(-3, 3)
    plt.ylim(-3, 3)
    plt.title(f"Sectoring {sectoring_angle}° → Interferers: {interferers}")
    plt.show()

    return interferers


def main():

    # inputs
    area = area_input() # Area in m^2
    user_density = user_density_input() # User density in user/km^2
    min_c2i = min_carrier_to_interference_ratio_input() # Minimum carrier to interference ratio
    erlang_per_user = erlang_per_user_input()
    trunk_bw = trunk_bandwidth_input() # Trunk bandwidth in MHz
    total_bw = total_bandwidth_input() # Total bandwidth in MHz
    pb = block_probability_input()

    # Displaying inputs
    print("Your inputs are:")
    print(f"Area: {area} m^2 \n")
    area = area / 1000000 # Convert area to km^2
    print(f"User Density: {user_density} user/km^2 \n")
    print(f"Minimum Signal to Noise Ratio: {min_c2i}\n")
    print(f"Erlang per user: {erlang_per_user} \n")
    print(f"Trunk Bandwidth: {trunk_bw} MHz\n")
    print(f"Total Bandwidth of a cell: {total_bw} MHz \n")
    print(f"Block Probability: {pb}")

    # Constants
    N = [3, 4, 7, 9, 12, 13, 16, 19]  # Reuse factors
    # Define sectoring options with their number of sectors
    sectoring_dict = {
        'Omni (360°)': 1,
        '180° sectoring': 2,
        '120° sectoring': 3,
        '60° sectoring': 6
    }

    valid_n_per_N = {}

    for reuse_factor in N:
        valid_sectoring = []
        for name, sectors in sectoring_dict.items():
            #n = 6/sectors # Number of interferers
            n = count_interferers_and_plot(360/sectors)
            print(f"Number of interferers for {name}: {n}")
            CIR = (3 * reuse_factor) / n  # Co-channel interference approximation
            if CIR >= min_c2i:
                valid_sectoring.append(name)
        valid_n_per_N[reuse_factor] = valid_sectoring
        #print(f"N = {reuse_factor} --> Valid sectoring options: {valid_sectoring}")

    #cells calculations
    number_of_users = area * user_density
    total_erlang = number_of_users * erlang_per_user

    number_of_trunks_per_cluster = math.floor(total_bw/trunk_bw) #flooring is used to make sure the bandwidth is not exceeded

    best_option = None
    min_cells = float('inf')

    # Calculating the number of cells required for all combinations and the best option
    print("\nReuse Factor and Sectoring Options --> Required Cells:")
    for reuse_factor, sectorings in valid_n_per_N.items():
        for sector in sectorings:
            sectors = sectoring_dict[sector]
            trunks_per_sector = math.floor(number_of_trunks_per_cluster/ (reuse_factor * sectors))
            if trunks_per_sector == 0:
                continue
            #print(f"trunks_per_cell: {trunks_per_cell}")
            erlang_per_sector = inverse_erlang_b(trunks_per_sector, pb)

            # The /sectors is used to get the number of cells
            # Since total_erlang / erlang_per_sector gives the number of sectors, we need to divide by the number of sectors to get the cells
            total_cells = math.ceil(total_erlang / erlang_per_sector / sectors)

            print(f"N = {reuse_factor}, Sectoring = {sector} --> Cells: {total_cells}")

            if total_cells < min_cells:
                min_cells = total_cells
                best_option = (reuse_factor, sector)

    if best_option:
        print(f"\nBest Option → Sectoring = {best_option[1]}, Total Cells = {min_cells}")


#testing_erlang = find_number_of_trunks(0.033, 12)
#print(f"Testing Erlang: {testing_erlang}")

main()


