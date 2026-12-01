"""Functions used in preparing Guido's gorgeous lasagna.
"""

EXPECTED_BAKE_TIME = 40

def bake_time_remaining(elapsed_bake_time):
    """Calculate how many minutes the lasagna still needs to bake based on the EXPECTED_BAKE_TIME constant.
    
    Parameters:
        elapsed_bake_time (int): Time the lasagna has been baking in the oven.
    
    Returns:
        int: The total number of minutes the lasagna still needs."""
    time_needed = EXPECTED_BAKE_TIME - elapsed_bake_time
    return time_needed

PREPARATION_TIME = 2
def preparation_time_in_minutes(number_of_layers):
    """Calculate the number of minutes you would spend making these layers
    
    Parameters:
        number_of_layers (int): The number of layers in the lasagna.
    
    Returns:
        int: The total time needed (in minutes) for preparing the layers."""
    return number_of_layers * PREPARATION_TIME

def elapsed_time_in_minutes(number_of_layers , elapsed_bake_time):
    """Calculate the elapsed cooking time.
    
    Parameters:
        number_of_layers (int): The number of layers in the lasagna.
        elapsed_bake_time (int): Time the lasagna has been baking in the oven.
    
    Returns:
        int: The total time elapsed (in minutes) preparing and baking."""
    return (number_of_layers * PREPARATION_TIME) + elapsed_bake_time