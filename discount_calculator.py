import flet as ft

def main(page):
    page.title = 'Калькулятор скидок'
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.window_width = 360
    page.min_width = 360
    page.max_width = 360
    page.window_height = 640

    price_input = ft.TextField(label="Цена", text_align=ft.TextAlign.RIGHT, keyboard_type=ft.KeyboardType.NUMBER, on_change=lambda e: calculate(e))
    discount_input = ft.TextField(label="Скидка", suffix="%", max_length=2, text_align=ft.TextAlign.RIGHT, keyboard_type=ft.KeyboardType.PHONE, on_change=lambda e: calculate(e))
    discount_amount = ft.Text(value=f"Cумма скидки: 0 ₽", size = 30, text_align=ft.TextAlign.LEFT)
    final_price = ft.Text(value=f"Цена со скидкой: 0 ₽", size = 30, text_align=ft.TextAlign.LEFT)

    def calculate(e):
        try:
            initial_price = float(price_input.value) if price_input.value else 0.0
        except ValueError:
            initial_price = 0.0
        try:
            discount = int(discount_input.value) if discount_input.value else 0
        except ValueError:
            discount = 0
        amount = round(initial_price * discount / 100, 2)
        final = initial_price - amount
        discount_amount.value = f"Сумма скидки: {amount} ₽"
        final_price.value = f"Цена со скидкой: {final} ₽"
        page.update()
    
    page.add(price_input, discount_input, discount_amount, final_price)
ft.run(main)