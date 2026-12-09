import allure
import pytest

from ui_tests.constants import HIGH_GLUCOSE_LIMIT, LOW_GLUCOSE_LIMIT, GlucoseLabel

NORMAL_GLUCOSE = "6.2"


@allure.title("При глюкозе {value} появляется одна тревога")
@pytest.mark.parametrize("value", [LOW_GLUCOSE_LIMIT, HIGH_GLUCOSE_LIMIT])
def test_alert_at_boundary(dashboard, pump_id, value):
    dashboard.select_pump(pump_id)
    dashboard.expect_no_reading()
    before = dashboard.alert_count()
    dashboard.send_glucose(value)
    dashboard.expect_alert_count(before + 1)


@allure.title("Вторая тревога прибавляется к первой")
def test_add_alert_to_existing(dashboard, pump_id):
    dashboard.select_pump(pump_id)
    dashboard.expect_no_reading()
    dashboard.send_glucose(LOW_GLUCOSE_LIMIT)
    dashboard.expect_alert_count(1)

    dashboard.send_glucose(HIGH_GLUCOSE_LIMIT)
    dashboard.expect_alert_count(2)


@allure.title("При нормальной глюкозе список тревог пуст")
def test_normal_glucose_does_not_add_alert(dashboard, pump_id):
    dashboard.select_pump(pump_id)
    dashboard.expect_no_reading()
    dashboard.send_glucose(NORMAL_GLUCOSE)
    dashboard.expect_glucose(NORMAL_GLUCOSE, GlucoseLabel.NORMAL.value)
    dashboard.expect_no_alerts()
