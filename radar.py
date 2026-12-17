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

def velocity_from_doppler(doppler_freq, wavelength):
    """
    Calculate the velocity of a target based on the Doppler shift of the radar signal.

    Parameters:
    doppler_freq (float): The Doppler frequency shift in Hz.
    wavelength (float): The wavelength of the radar signal in meters.

    Returns:
    float: The velocity of the target in meters per second.
    """
    return (doppler_freq * wavelength) / 2