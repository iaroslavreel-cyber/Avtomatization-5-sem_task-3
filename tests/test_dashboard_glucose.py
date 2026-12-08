import allure
import pytest


@allure.title("Глюкоза {value}, подпись «{label}»")
@pytest.mark.parametrize(
    "value, label",
    [
        ("4.4", "Низкий"),
        ("4.5", "Низкий"),
        ("4.6", "Норма"),
        ("9.9", "Норма"),
        ("10.0", "Высокий"),
        ("10.1", "Высокий"),
    ],
    ids=["below-low", "at-low", "above-low", "below-high", "at-high", "above-high"],
)
def test_glucose_at_boundaries(dashboard, value, label):
    dashboard.send_glucose(value)
    dashboard.expect_glucose(value, label)


@allure.title("Пустое значение отклоняется")
def test_empty_glucose(dashboard):
    dashboard.send_glucose("")
    dashboard.expect_empty_input_rejected()
