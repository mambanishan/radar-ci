from radar import range_from_delay, velocity_from_doppler


def test_echo_after_1_microsecond_is_150_m():
    answer = range_from_delay(0.000001)
    assert round(answer) == 150


def test_velocity_from_doppler():
    answer = velocity_from_doppler(5000, 0.0039)
    assert round(answer, 2) == 9.75


def test_zero_delay_is_zero_range():
    assert range_from_delay(0) == 0
