from dataclasses import field
import math
import flet as ft


@ft.control
class CalcButton(ft.Button):
    expand: int = field(default_factory=lambda: 1)


@ft.control
class DigitButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.WHITE_24
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class ActionButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.ORANGE
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class ExtraActionButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.BLUE_GREY_100
    color: ft.Colors = ft.Colors.BLACK


@ft.control
class SciButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.BLUE_GREY_700
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class CalculatorApp(ft.Container):
    def init(self):
        self.reset()
        self.sci_mode = False
        self.width = 360
        self.bgcolor = ft.Colors.BLACK
        self.border_radius = ft.BorderRadius.all(20)
        self.padding = 20
        self.result = ft.Text(value="0", color=ft.Colors.WHITE, size=24)

        self.mode_button = ft.TextButton(
            content="科学計算: OFF",
            style=ft.ButtonStyle(color=ft.Colors.ORANGE),
            on_click=self.toggle_sci_mode,
        )

        # 科学計算モード用のボタン行（8個）
        self.sci_row1 = ft.Row(
            visible=False,
            controls=[
                SciButton(content="sin", on_click=self.button_clicked),
                SciButton(content="cos", on_click=self.button_clicked),
                SciButton(content="tan", on_click=self.button_clicked),
                SciButton(content="π", on_click=self.button_clicked),
            ],
        )
        self.sci_row2 = ft.Row(
            visible=False,
            controls=[
                SciButton(content="log", on_click=self.button_clicked),
                SciButton(content="ln", on_click=self.button_clicked),
                SciButton(content="√", on_click=self.button_clicked),
                SciButton(content="x²", on_click=self.button_clicked),
            ],
        )

        self.content = ft.Column(
            controls=[
                ft.Row(
                    controls=[self.mode_button],
                    alignment=ft.MainAxisAlignment.START,
                ),
                ft.Row(
                    controls=[self.result],
                    alignment=ft.MainAxisAlignment.END,
                ),
                self.sci_row1,
                self.sci_row2,
                ft.Row(
                    controls=[
                        ExtraActionButton(content="AC", on_click=self.button_clicked),
                        ExtraActionButton(content="+/-", on_click=self.button_clicked),
                        ExtraActionButton(content="%", on_click=self.button_clicked),
                        ActionButton(content="/", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        DigitButton(content="7", on_click=self.button_clicked),
                        DigitButton(content="8", on_click=self.button_clicked),
                        DigitButton(content="9", on_click=self.button_clicked),
                        ActionButton(content="*", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        DigitButton(content="4", on_click=self.button_clicked),
                        DigitButton(content="5", on_click=self.button_clicked),
                        DigitButton(content="6", on_click=self.button_clicked),
                        ActionButton(content="-", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        DigitButton(content="1", on_click=self.button_clicked),
                        DigitButton(content="2", on_click=self.button_clicked),
                        DigitButton(content="3", on_click=self.button_clicked),
                        ActionButton(content="+", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        DigitButton(
                            content="0", expand=2, on_click=self.button_clicked
                        ),
                        DigitButton(content=".", on_click=self.button_clicked),
                        ActionButton(content="=", on_click=self.button_clicked),
                    ]
                ),
            ]
        )

    def toggle_sci_mode(self, e):
        self.sci_mode = not self.sci_mode
        self.sci_row1.visible = self.sci_mode
        self.sci_row2.visible = self.sci_mode
        self.mode_button.content = (
            "科学計算: ON" if self.sci_mode else "科学計算: OFF"
        )
        self.update()

    def button_clicked(self, e):
        data = e.control.content
        if self.result.value == "Error" or data == "AC":
            self.result.value = "0"
            self.reset()

        elif data in ("1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "."):
            if self.result.value == "0" or self.new_operand:
                self.result.value = data
                self.new_operand = False
            else:
                self.result.value = self.result.value + data

        elif data == "π":
            self.result.value = str(round(math.pi, 8))
            self.new_operand = True

        elif data in ("sin", "cos", "tan", "log", "ln", "√", "x²"):
            try:
                val = float(self.result.value)
                if data == "sin":
                    res = round(math.sin(math.radians(val)), 8)
                elif data == "cos":
                    res = round(math.cos(math.radians(val)), 8)
                elif data == "tan":
                    if val % 180 == 90:
                        raise ValueError("Undefined")
                    res = round(math.tan(math.radians(val)), 8)
                elif data == "log":
                    if val <= 0:
                        raise ValueError("Domain error")
                    res = round(math.log10(val), 8)
                elif data == "ln":
                    if val <= 0:
                        raise ValueError("Domain error")
                    res = round(math.log(val), 8)
                elif data == "√":
                    if val < 0:
                        raise ValueError("Domain error")
                    res = round(math.sqrt(val), 8)
                elif data == "x²":
                    res = round(val**2, 8)
                self.result.value = str(self.format_number(res))
                self.new_operand = True
            except Exception:
                self.result.value = "Error"
                self.reset()

        elif data in ("+", "-", "*", "/"):
            self.result.value = str(
                self.calculate(
                    self.operand1, float(self.result.value), self.operator
                )
            )
            self.operator = data
            if self.result.value == "Error":
                self.operand1 = 0
            else:
                self.operand1 = float(self.result.value)
            self.new_operand = True

        elif data == "=":
            self.result.value = str(
                self.calculate(
                    self.operand1, float(self.result.value), self.operator
                )
            )
            self.reset()

        elif data == "%":
            self.result.value = str(
                self.format_number(float(self.result.value) / 100)
            )
            self.reset()

        elif data == "+/-":
            if float(self.result.value) > 0:
                self.result.value = "-" + str(self.result.value)
            elif float(self.result.value) < 0:
                self.result.value = str(
                    self.format_number(abs(float(self.result.value)))
                )

        self.update()

    def format_number(self, num):
        if num % 1 == 0:
            return int(num)
        else:
            return num

    def calculate(self, operand1, operand2, operator):
        if operator == "+":
            return self.format_number(operand1 + operand2)
        elif operator == "-":
            return self.format_number(operand1 - operand2)
        elif operator == "*":
            return self.format_number(operand1 * operand2)
        elif operator == "/":
            if operand2 == 0:
                return "Error"
            else:
                return self.format_number(operand1 / operand2)

    def reset(self):
        self.operator = "+"
        self.operand1 = 0
        self.new_operand = True


def main(page: ft.Page):
    page.title = "関数電卓アプリ"
    calc = CalculatorApp()
    page.add(calc)


if __name__ == "__main__":
    ft.run(main)