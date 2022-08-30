import tkinter as tk


root = tk.Tk()
root.title("Password Generator")
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
width = 800
height = 600
offset_x = (screen_width - width) // 2
offset_y = (screen_height - height) // 2
root.geometry(f"{width}x{height}+{offset_x}+{offset_y}")
root["padx"] = 32
root["pady"] = 16

for i in range(15):
    root.grid_columnconfigure(i, weight=1)


# Options Input Labels:
labels = [
    "Password Length",
    "Include Symbols",
    "Include Numbers",
    "Include Lowercase Characters",
    "Include Uppercase Characters",
    "Exclude Similar Characters",
    "Include Ambiguous Characters",
    "Generate On Your Device",
    "Auto-Select",
    "Save My Preference",
]

for i, label in enumerate(labels):
    tk.Label(root, text=label).grid(
        row=i, column=0, sticky="w", padx=(0, 35), pady=(0, 7)
    )

# Option Input Vars:
password_length = tk.IntVar(root)
password_length.set(16)

include_symbols = tk.IntVar(root)
include_symbols.set(1)

include_numbers = tk.IntVar(root)
include_numbers.set(1)

include_lowercase_characters = tk.IntVar(root)
include_lowercase_characters.set(1)

include_uppercase_characters = tk.IntVar(root)
include_uppercase_characters.set(1)

exclude_similar_characters = tk.IntVar(root)
exclude_similar_characters.set(1)

exclude_ambiguous_characters = tk.IntVar(root)
exclude_ambiguous_characters.set(0)

generate_on_your_device = tk.IntVar(root)
generate_on_your_device.set(1)

auto_select = tk.IntVar(root)
auto_select.set(0)

save_my_preference = tk.IntVar(root)
save_my_preference.set(0)

# Commands
def something():
    pass


# Options Inputs:
password_length_input = tk.OptionMenu(
    root, password_length, *list(range(8, 61)), command=something
)
password_length_input.grid(row=0, column=1, sticky="w")

include_symbols_input = tk.Checkbutton(
    root,
    text="( e.g. @#$% )",
    variable=include_symbols,
    onvalue=1,
    offvalue=0,
    command=something,
)
include_symbols_input.grid(row=1, column=1, sticky="w")

include_numbers_input = tk.Checkbutton(
    root,
    text="( e.g. 1234567890 )",
    variable=include_numbers,
    onvalue=1,
    offvalue=0,
    command=something,
)
include_numbers_input.grid(row=2, column=1, sticky="w")

include_lowercase_characters_input = tk.Checkbutton(
    root,
    text="( e.g. abcdefg... )",
    variable=include_lowercase_characters,
    onvalue=1,
    offvalue=0,
    command=something,
)
include_lowercase_characters_input.grid(row=3, column=1, sticky="w")

include_uppercase_characters_input = tk.Checkbutton(
    root,
    text="( e.g. ABCDEFG... )",
    variable=include_uppercase_characters,
    onvalue=1,
    offvalue=0,
    command=something,
)
include_uppercase_characters_input.grid(row=4, column=1, sticky="w")

exclude_similar_characters_input = tk.Checkbutton(
    root,
    text="( e.g. i, I, 1, L, o, O, 0 )",
    variable=exclude_similar_characters,
    onvalue=1,
    offvalue=0,
    command=something,
)
exclude_similar_characters_input.grid(row=5, column=1, sticky="w")

exclude_ambiguous_characters_input = tk.Checkbutton(
    root,
    text="( {}[]()/\\'\"`~,;:.<> )",
    variable=exclude_ambiguous_characters,
    onvalue=1,
    offvalue=0,
    command=something,
)
exclude_ambiguous_characters_input.grid(row=6, column=1, sticky="w")

generate_on_your_device_input = tk.Checkbutton(
    root,
    text="( do NOT send across the internet )",
    variable=generate_on_your_device,
    onvalue=1,
    offvalue=0,
    command=something,
)
generate_on_your_device_input.grid(row=7, column=1, sticky="w")

auto_select_input = tk.Checkbutton(
    root,
    text="( select the password automatically )",
    variable=auto_select,
    onvalue=1,
    offvalue=0,
    command=something,
)
auto_select_input.grid(row=8, column=1, sticky="w")

save_my_preference_input = tk.Checkbutton(
    root,
    text="( save all the setting above for later use )",
    variable=save_my_preference,
    onvalue=1,
    offvalue=0,
    command=something,
)
save_my_preference_input.grid(row=9, column=1, sticky="w")


# Main Buttons:
button_frame = tk.Canvas(root)
button_frame.grid(row=10, column=1, sticky="nswe", pady=(10, 10))

generate_password_button = tk.Button(
    button_frame, text="Generate Password", relief="raised"
)
generate_password_button.grid(row=10, column=1, sticky="w")

text_editor_button = tk.Button(button_frame, text="Text Editor", relief="raised")
text_editor_button.grid(row=10, column=2, sticky="w")

advanced_button = tk.Button(button_frame, text="Advanced...", relief="raised")
advanced_button.grid(row=10, column=3, sticky="w")


# Generated Password:
generated_password_frame = tk.Canvas(root, relief="raised")
generated_password_frame.grid(row=11, column=0, sticky="we", pady=(10, 10))

tk.Label(generated_password_frame, text="Your New Password").grid(
    row=11, column=0, sticky="w", padx=(0, 35)
)

generated_password_input = tk.Entry(generated_password_frame)
generated_password_input.grid(row=11, column=1, columnspan=4, sticky="nsew")

# copy_button = tk.Button(generated_password_frame, text="Copy", relief="raised")
# copy_button.grid(row=0, column=4, stick='w')

root.mainloop()
