import allure
import pytest


LOW_LIMIT = "4.5"
HIGH_LIMIT = "10.0"
NORMAL_GLUCOSE = "6.2"


@allure.title("При глюкозе {value} появляется одна тревога")
@pytest.mark.parametrize("value", [LOW_LIMIT, HIGH_LIMIT])
def test_alert_at_boundary(dashboard, value):
    before = dashboard.alert_count()
    dashboard.send_glucose(value)
    dashboard.expect_alert_count(before + 1)


@allure.title("Вторая тревога прибавляется к первой")
def test_add_alert_to_existing(dashboard):
    dashboard.send_glucose(LOW_LIMIT)
    dashboard.expect_alert_count(1)

    dashboard.send_glucose(HIGH_LIMIT)
    dashboard.expect_alert_count(2)


@allure.title("При нормальной глюкозе список тревог пуст")
def test_normal_glucose_does_not_add_alert(dashboard):
    dashboard.send_glucose(NORMAL_GLUCOSE)
    dashboard.expect_glucose(NORMAL_GLUCOSE, "Норма")
    dashboard.expect_no_alerts()
