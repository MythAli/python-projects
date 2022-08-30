import pyperclip
import tkinter as tk
from tkinter import ttk
import json

import my_generator


root = tk.Tk()
style = ttk.Style(root)
root.title("Password Generator")
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
width = 950
height = 400
offset_x = (screen_width - width) // 2
offset_y = (screen_height - height) // 2
root.geometry(f"{width}x{height}+{offset_x}+{offset_y}")
root["padx"] = 32
root["pady"] = 16
button_txt_color = "#7a7a7a"

# *************
# Option Input Vars:
# *************
password_length = tk.IntVar(root)
include_symbols = tk.IntVar(root)
include_numbers = tk.IntVar(root)
include_lowercase_characters = tk.IntVar(root)
include_uppercase_characters = tk.IntVar(root)
exclude_ambiguous_characters = tk.IntVar(root)
auto_select = tk.IntVar(root)


# *************
# Initial Var Values:
# *************
def get_settings():
    try:
        with open("filterSettings.json", "r", encoding="utf-8") as testfile:
            data = json.load(testfile)
    except FileNotFoundError:
        data = {}
    return data


settings = get_settings()

password_length.set(settings.get("p_l") if settings.get("p_l") is not None else 16)
include_symbols.set(settings.get("i_s") if settings.get("i_s") is not None else 1)
include_numbers.set(settings.get("i_n") if settings.get("i_n") is not None else 1)
include_lowercase_characters.set(
    settings.get("i_l_c") if settings.get("i_l_c") is not None else 1
)
include_uppercase_characters.set(
    settings.get("i_u_c") if settings.get("i_u_c") is not None else 1
)
exclude_ambiguous_characters.set(
    settings.get("e_a_c") if settings.get("e_a_c") is not None else 0
)
auto_select.set(settings.get("a_s") if settings.get("a_s") is not None else 0)

# *************
# Commands
# *************
def generate():
    global generated_password_input
    p_l = password_length.get()
    i_s = include_symbols.get()
    i_n = include_numbers.get()
    i_l_c = include_lowercase_characters.get()
    i_u_c = include_uppercase_characters.get()
    e_a_c = exclude_ambiguous_characters.get()
    password = my_generator.run(p_l, i_s, i_n, i_l_c, i_u_c, e_a_c)
    create_password_entry(password)


def generate_om(_):
    generate()


def auto_select_f():
    global generated_password_input
    global auto_select
    if auto_select.get():
        generated_password_input.selection_range(0, tk.END)
    else:
        generated_password_input.selection_range(0, 0)


def copy():
    global generated_password_input
    pyperclip.copy(generated_password_input.get())


def save_my_preference_f(frame):
    settings = {
        "p_l": password_length.get(),
        "i_s": include_symbols.get(),
        "i_n": include_numbers.get(),
        "i_l_c": include_lowercase_characters.get(),
        "i_u_c": include_uppercase_characters.get(),
        "e_a_c": exclude_ambiguous_characters.get(),
        "a_s": auto_select.get(),
    }

    try:
        with open("filterSettings.json", "w", encoding="utf-8") as testfile:
            json.dump(settings, testfile)
    except:
        print("Something went wrong")

    data = get_settings()

    if settings == data:
        text = "Saved Successfully"
        color = "green"
    else:
        text = "Failed to Save"
        color = "red"
    tk.Label(frame, text=text, fg=color).grid(row=0, column=2, sticky="w")


# *************
# Options Input Labels:
# *************
labels = [
    "Password Length:",
    "Include Symbols:",
    "Include Numbers:",
    "Include Lowercase Characters:",
    "Include Uppercase Characters:",
    "Include Ambiguous Characters:",
    "Auto-Select:",
]

for i, label in enumerate(labels):
    tk.Label(root, text=label).grid(
        row=i, column=0, sticky="w", padx=(0, 35), pady=(0, 7)
    )

# *************
# Options Inputs:
# *************
password_length_input = tk.OptionMenu(
    root, password_length, *list(range(8, 61)), command=generate_om
)
password_length_input.grid(row=0, column=1, sticky="w")

include_symbols_input = tk.Checkbutton(
    root,
    text="( e.g. @#$% )",
    variable=include_symbols,
    onvalue=1,
    offvalue=0,
    command=generate,
    cursor="hand2",
)
include_symbols_input.grid(row=1, column=1, sticky="w")

include_numbers_input = tk.Checkbutton(
    root,
    text="( e.g. 1234567890 )",
    variable=include_numbers,
    onvalue=1,
    offvalue=0,
    command=generate,
    cursor="hand2",
)
include_numbers_input.grid(row=2, column=1, sticky="w")

include_lowercase_characters_input = tk.Checkbutton(
    root,
    text="( e.g. abcdefg... )",
    variable=include_lowercase_characters,
    onvalue=1,
    offvalue=0,
    command=generate,
    cursor="hand2",
)
include_lowercase_characters_input.grid(row=3, column=1, sticky="w")

include_uppercase_characters_input = tk.Checkbutton(
    root,
    text="( e.g. ABCDEFG... )",
    variable=include_uppercase_characters,
    onvalue=1,
    offvalue=0,
    command=generate,
    cursor="hand2",
)
include_uppercase_characters_input.grid(row=4, column=1, sticky="w")


exclude_ambiguous_characters_input = tk.Checkbutton(
    root,
    text="( e.g. 0, O, 1, l, I, | )",
    variable=exclude_ambiguous_characters,
    onvalue=1,
    offvalue=0,
    command=generate,
    cursor="hand2",
)
exclude_ambiguous_characters_input.grid(row=5, column=1, sticky="w")

auto_select_input = tk.Checkbutton(
    root,
    text="( select the password automatically )",
    variable=auto_select,
    onvalue=1,
    offvalue=0,
    command=auto_select_f,
    cursor="hand2",
)
auto_select_input.grid(row=6, column=1, sticky="w")


# *************
# Generate & Save Preference Buttons:
# *************
buttonsFrame = tk.LabelFrame(root, borderwidth=0, highlightthickness=0)
buttonsFrame.grid(row=7, column=1, columnspan=2, pady=(4, 9), stick="w")

generateButton = tk.Button(
    buttonsFrame,
    text="Generate",
    relief="raised",
    fg=button_txt_color,
    cursor="hand2",
    width=30,
    command=generate,
)
generateButton.grid(row=0, column=0, stick="w", padx=(0, 5), ipadx=5, ipady=8)

save_my_preference_input = tk.Button(
    buttonsFrame,
    text="Save My Preferences",
    relief="raised",
    fg=button_txt_color,
    cursor="hand2",
    command=lambda: save_my_preference_f(buttonsFrame),
)
save_my_preference_input.grid(row=0, column=1, sticky="w", ipadx=5, ipady=8)


# *************
# Generated Password Sections:
# *************
tk.Label(root, text="Your New Password:").grid(
    row=8, column=0, sticky="w", padx=(0, 35), pady=(0, 7)
)


def create_password_entry(text):
    global generated_password_input
    style.configure("padded.TEntry", padding=[5, 8, 5, 8])
    generated_password_input = ttk.Entry(
        root, width=60, style="padded.TEntry", foreground="#0e6bff"
    )
    generated_password_input.grid(row=8, column=1, sticky="ew")
    generated_password_input.insert(0, text)
    auto_select_f()


create_password_entry("Your new password will appear here")
generate()

copy_button = tk.Button(
    root,
    text="Copy",
    relief="raised",
    fg=button_txt_color,
    cursor="hand2",
    command=copy,
)
copy_button.grid(row=8, column=2, stick="w", padx=(5, 0), ipadx=5, ipady=8)


# *************
# Run Event Loop:
# *************
root.mainloop()
