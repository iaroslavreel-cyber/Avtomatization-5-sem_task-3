import allure


@allure.title("Глюкоза 4.5 отмечается как низкая")
def test_glucose_at_lower_boundary(dashboard):
    value = "4.5"
    dashboard.send_glucose(value)
    dashboard.expect_glucose(value, "Низкий")
