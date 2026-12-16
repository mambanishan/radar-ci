SPEED_OF_LIGHT = 299792458  # Speed of light in meters per second

def range_from_delay(delay):
    """
    Calculate the range to a target based on the time delay of the radar signal.

    Parameters:
    delay (float): The time delay of the radar signal in seconds.

    Returns:
    float: The range to the target in meters.
    """
    return (delay * SPEED_OF_LIGHT) / 2
