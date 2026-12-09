import allure
from playwright.sync_api import Page, expect


DASHBOARD_URL = "https://ips.alexgallax-edu.ru/dashboard"
NO_READING = "--"


class DashboardPage:
    def __init__(self, page: Page):
        self.page = page
        main = page.get_by_role("main")
        card = main.get_by_role("region", name="Текущий уровень глюкозы")
        self.glucose_value = card.locator(".glucose-value")
        self.glucose_label = card.locator(".glucose-level-label")
        self.pump_input = main.get_by_placeholder("например, student_ivanov", exact=True)
        self.apply_button = main.get_by_role("button", name="Применить", exact=True)

        sidebar = page.get_by_role("complementary")
        self.glucose_input = sidebar.get_by_role("textbox", name="Значение глюкозы")
        self.send_button = sidebar.get_by_role("button", name="Отправить", exact=True)
        self.input_error = sidebar.get_by_text("Введите корректное число", exact=True)
        self.alerts_link = sidebar.get_by_role("link", name="Тревоги")
        self.alert_badge = self.alerts_link.locator("#alarms")

    @allure.step("Открыть дашборд")
    def open(self):
        response = self.page.goto(DASHBOARD_URL, wait_until="domcontentloaded")
        assert response and response.ok, "Не удалось открыть дашборд"
        expect(self.pump_input, "Поле ID помпы не загрузилось").to_be_visible()

    @allure.step("Выбрать помпу {pump_id}")
    def select_pump(self, pump_id):
        self.pump_input.fill(pump_id)
        self.apply_button.click()
        expect(self.apply_button, "Помпа не выбрана").to_be_disabled()

        # Перезагрузка убирает незавершённые запросы старой помпы.
        self.page.reload(wait_until="domcontentloaded")
        expect(self.pump_input, "ID помпы не сохранился").to_have_value(pump_id)

    @allure.step("Проверить отсутствие показаний у новой помпы")
    def expect_no_reading(self):
        expect(self.glucose_value, "У новой помпы ещё нет показаний").to_have_text(NO_READING)

    @allure.step("Отправить значение «{value}» через Devpanel")
    def send_glucose(self, value):
        self.glucose_input.fill(value)
        self.send_button.click()

    @allure.step("Проверить показание {value} и подпись «{label}»")
    def expect_glucose(self, value, label):
        expect(self.glucose_value, f"Ожидалось показание {value}").to_have_text(value)
        expect(self.glucose_label, f"Для {value} ожидалась подпись «{label}»").to_have_text(label)

    @allure.step("Проверить ошибку при пустом вводе")
    def expect_empty_input_rejected(self):
        expect(self.input_error, "Devpanel должен сообщить об ошибке").to_be_visible()
        expect(self.glucose_value, "Пустой ввод изменил показание").to_have_text(NO_READING)

    def alert_count(self):
        if self.alert_badge.count() == 0:
            return 0
        return int(self.alert_badge.inner_text())

    @allure.step("Проверить счётчик тревог {count}")
    def expect_alert_count(self, count):
        expect(self.alert_badge, f"Возле «Тревоги» должно быть {count}").to_have_text(str(count))
        expect(self.alert_badge, "Счётчик тревог должен быть виден").to_be_visible()

    @allure.step("Обновить список и проверить, что тревог нет")
    def expect_no_alerts(self):
        self.alerts_link.click()
        with self.page.expect_response("**/alerts") as response:
            self.page.get_by_role("button", name="Обновить", exact=True).click()
        assert response.value.ok, "Список тревог не загрузился"
        no_alerts = self.page.get_by_text("Активных тревог нет", exact=True)
        expect(no_alerts, "Для нормальной глюкозы тревог быть не должно").to_be_visible()
