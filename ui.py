
import customtkinter as ctk
from calculator import calculate


def create_ui(app):

    first_number = None
    operator = None

    # Main Frame
    main_frame = ctk.CTkFrame(
        app,
        width=360,
        height=540
    )
    main_frame.pack()
    main_frame.pack_propagate(False)

    # Display
    display = ctk.CTkEntry(
        master=main_frame,
        width=320,
        height=60,
        justify="right",
        font=("Arial", 28)
    )
    display.pack(pady=(25, 20))

    # Buttons Frame
    buttons_frame = ctk.CTkFrame(
        master=main_frame,
        width=320,
        height=400,
        fg_color="transparent"
    )
    buttons_frame.pack()
    buttons_frame.pack_propagate(False)

    for col in range(4):
        buttons_frame.grid_columnconfigure(col, weight=1)

    buttons = [
        ["7", "8", "9", "/"],
        ["4", "5", "6", "*"],
        ["1", "2", "3", "-"],
        ["C", "0", ".", "+"],
        ["="]
    ]

    def handle_button(value):
        nonlocal first_number, operator

        current = display.get()

        # Clear
        if value == "C":
            display.delete(0, "end")
            first_number = None
            operator = None
            return

        # Operators
        if value in ["+", "-", "*", "/"]:
            if not current:
                return

            try:
                first_number = float(current)
                operator = value
                display.delete(0, "end")

            except ValueError:
                return

            return

        # Equal
        if value == "=":
            if first_number is None or operator is None or not current:
                return

            try:
                second_number = float(current)
                result = calculate(
                    first_number,
                    operator,
                    second_number
                )

                display.delete(0, "end")
                display.insert("end", str(result))

                first_number = None
                operator = None

            except ValueError:
                display.delete(0, "end")
                display.insert("end", "Error")

            return

        # Decimal point
        if value == ".":
            if "." in current:
                return

            if not current:
                display.insert("end", "0")

        # Numbers
        display.insert("end", value)

    # Create Buttons
    for row_index, row in enumerate(buttons):
        for col_index, text in enumerate(row):

            button_color = (
                "#2563EB"
                if text in ["/", "*", "-", "+", "="]
                else "#303846"
            )

            button = ctk.CTkButton(
                master=buttons_frame,
                text=text,
                width=70,
                height=60,
                fg_color=button_color,
                hover_color="#46566d",
                command=lambda value=text: handle_button(value)
            )

            if text == "=":
                button.grid(
                    row=row_index,
                    column=0,
                    columnspan=4,
                    padx=5,
                    pady=5,
                    sticky="ew"
                )
            else:
                button.grid(
                    row=row_index,
                    column=col_index,
                    padx=5,
                    pady=5
                )
