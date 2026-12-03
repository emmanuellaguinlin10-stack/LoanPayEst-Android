
__version__ = "1.0.0"

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.metrics import dp
from kivy.core.window import Window


class LoanPayEst(App):

    def build(self):
        Window.clearcolor = (0.94, 0.97, 1, 1)

        layout = BoxLayout(
            orientation="vertical",
            padding=dp(20),
            spacing=dp(12)
        )

        title = Label(
            text="[b]LoanPayEst[/b]\nLoan Payment Estimator",
            markup=True,
            color=(0.05, 0.2, 0.45, 1),
            font_size="25sp",
            size_hint_y=None,
            height=dp(85)
        )
        layout.add_widget(title)

        self.loan = self.add_input(layout, "Loan Amount")
        self.rate = self.add_input(layout, "Annual Interest Rate (%)")
        self.years = self.add_input(layout, "Loan Term (Years)")

        calculate = Button(
            text="Calculate Payment",
            size_hint_y=None,
            height=dp(50),
            background_color=(0.1, 0.35, 0.8, 1)
        )
        calculate.bind(on_press=self.calculate)
        layout.add_widget(calculate)

        clear = Button(
            text="Clear",
            size_hint_y=None,
            height=dp(45)
        )
        clear.bind(on_press=self.clear)
        layout.add_widget(clear)

        self.result = Label(
            text="Your results will appear here.",
            color=(0.05, 0.2, 0.45, 1),
            font_size="17sp"
        )
        layout.add_widget(self.result)

        return layout

    def add_input(self, layout, hint):
        field = TextInput(
            hint_text=hint,
            multiline=False,
            input_filter="float",
            size_hint_y=None,
            height=dp(50),
            font_size="17sp"
        )
        layout.add_widget(field)
        return field

    def calculate(self, instance):
        try:
            loan = float(self.loan.text)
            annual_rate = float(self.rate.text)
            years = float(self.years.text)

            if loan <= 0 or annual_rate < 0 or years <= 0:
                raise ValueError

            months = int(years * 12)
            if months <= 0:
                raise ValueError

            monthly_rate = annual_rate / 100 / 12

            if monthly_rate == 0:
                monthly = loan / months
            else:
                monthly = (
                    loan * monthly_rate *
                    (1 + monthly_rate) ** months
                    / ((1 + monthly_rate) ** months - 1)
                )

            total = monthly * months
            interest = total - loan

            self.result.text = (
                f"Monthly Payment: ₱{monthly:,.2f}\n"
                f"Total Payment: ₱{total:,.2f}\n"
                f"Total Interest: ₱{interest:,.2f}"
            )

        except ValueError:
            self.result.text = (
                "Please enter valid positive loan amount,\n"
                "interest rate (zero or higher), and loan term."
            )

    def clear(self, instance):
        self.loan.text = ""
        self.rate.text = ""
        self.years.text = ""
        self.result.text = "Your results will appear here."


if __name__ == "__main__":
    LoanPayEst().run()
