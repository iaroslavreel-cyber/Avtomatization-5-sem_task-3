import allure
import pytest

from ui_tests.constants import HIGH_GLUCOSE_LIMIT, LOW_GLUCOSE_LIMIT, GlucoseLabel


@allure.title("При отправке глюкозы {value} отображается это значение и подпись уровня «{label}»")
@pytest.mark.parametrize(
    "value, label",
    [
        pytest.param("4.4", GlucoseLabel.LOW.value, id="below-low"),
        pytest.param(LOW_GLUCOSE_LIMIT, GlucoseLabel.LOW.value, id="at-low"),
        pytest.param("4.6", GlucoseLabel.NORMAL.value, id="above-low"),
        pytest.param("9.9", GlucoseLabel.NORMAL.value, id="below-high"),
        pytest.param(HIGH_GLUCOSE_LIMIT, GlucoseLabel.HIGH.value, id="at-high"),
        pytest.param("10.1", GlucoseLabel.HIGH.value, id="above-high"),
    ],
)
def test_glucose_at_boundaries(dashboard, pump_id, value, label):
    dashboard.select_pump(pump_id)
    dashboard.expect_no_reading()
    dashboard.send_glucose(value)
    dashboard.expect_glucose(value, label)


@allure.title("Пустое значение отклоняется")
def test_empty_glucose(dashboard, pump_id):
    dashboard.select_pump(pump_id)
    dashboard.expect_no_reading()
    dashboard.send_glucose("")
    dashboard.expect_empty_input_rejected()
