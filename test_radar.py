from radar import range_from_delay


def test_echo_after_1_microsecond_is_150_m():
    answer = range_from_delay(0.000001)
    assert round(answer) == 150