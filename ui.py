import customtkinter as ctk


display = None
def create_ui(app):
    main_frame = ctk.CTkFrame(app, width=360, height=540)
    main_frame.pack()
    main_frame.pack_propagate(False)
    
    global display
    display = ctk.CTkEntry(master=main_frame, width=320, height=60, justify="right", font=("arial", 28))
    display.pack(pady=(25,20))
    buttons_frame = ctk.CTkFrame(master=main_frame,width=320,height=400,fg_color="transparent")
    buttons_frame.pack()
    buttons_frame.pack_propagate(False)
    for col in range(4):
        buttons_frame.grid_columnconfigure(col, weight=1)
    
    buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"]
]
  
        
    for row_index, row in enumerate(buttons):
        for col_index, text in enumerate(row):
            
            if text in ["/", "*", "-", "+", "="]:
                button_color = "#2563EB"
            else:
                button_color = "#303846"

            button = ctk.CTkButton(master=buttons_frame,text=text,width=70,height=60, fg_color=button_color, hover_color="#46566d", command=lambda value=text: handle_button(value))

            button.grid(row=row_index,column=col_index,padx=5,pady=5)
    
def handle_button(value):
    global display

    display.insert("end", value)