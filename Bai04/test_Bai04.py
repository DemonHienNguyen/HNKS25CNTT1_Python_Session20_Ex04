from Bai04 import calculate_actual_pay

def test_calculate_actual_pay_active():
    player = {
        "player_id": "P01",
        "name": "Faker",
        "role": "Mid Lane",
        "salary": 5000.0,
        "status": "Active"
    }

    assert calculate_actual_pay(player) == 5000.0


def test_calculate_actual_pay_benched():
    player = {
        "player_id": "P03",
        "name": "Ruler",
        "role": "ADC",
        "salary": 6000.0,
        "status": "Benched"
    }

    assert calculate_actual_pay(player) == 3000.0