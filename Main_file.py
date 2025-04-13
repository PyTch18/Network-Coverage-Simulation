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
        density = float(input("Enter the density in user/km^3: "))
        return density
    except ValueError:
        print("Invalid input. Please enter a numeric value.")
        return user_density_input()  # Retry if input is invalid

def min_signal_to_noise_ratio_input():
    """
    Prompt the user for the minimum signal-to-noise ratio and return it.
    """
    try:
        min_snr = float(input("Enter the minimum signal-to-noise ratio: "))
        return min_snr
    except ValueError:
        print("Invalid input. Please enter a numeric value.")
        return min_signal_to_noise_ratio_input()  # Retry if input is invalid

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

def main():

    # inputs
    area = area_input() # Area in m^
    user_density = user_density_input() # User density in user/km^3
    min_snr = min_signal_to_noise_ratio_input()
    erlang_per_user = erlang_per_user_input()
    trunk_bw = trunk_bandwidth_input() # Trunk bandwidth in MHz
    total_bw = total_bandwidth_input() # Total bandwidth in MHz
    pb = block_probability_input()

    print("Your inputs are:")
    print(f"Area: {area} m^2")
    area = area / 1000000 # Convert area to km^2
    print(f"User Density: {user_density} user/km^3")
    print(f"Minimum Signal to Noise Ratio: {min_snr}")
    print(f"Erlang per user: {erlang_per_user}")
    print(f"Trunk Bandwidth: {trunk_bw} MHz")
    print(f"Total Bandwidth: {total_bw} MHz")
    print(f"Block Probability: {pb}")

    #main calculations
    number_of_users = area * user_density
    total_erlang = number_of_users * erlang_per_user



