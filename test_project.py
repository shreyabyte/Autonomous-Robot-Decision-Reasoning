from project import monty_hall_simulation, birthday_paradox_simulation, bayes_update

def test_monty_hall_simulation():
    result = monty_hall_simulation(50000, "switch")
    assert 0.62 < result < 0.70
def test_birthday_paradox_simulation():
    result=birthday_paradox_simulation(23, 20000)
    assert 0.45<result<0.55
def test_bayes_update():
    result = bayes_update(0.1, 0.9, 0.9)
    assert round(result, 1) == 0.5