from tkinter import font, ttk


INK = "#1d1d1f"
BLUE = "#0066cc"
BLUE_FOCUS = "#0071e3"
CANVAS = "#ffffff"
PARCHMENT = "#f5f5f7"
PEARL = "#fafafc"
HAIRLINE = "#e0e0e0"
DARK_TILE = "#272729"


def apply_apple_theme(root):
    root.configure(background=PARCHMENT)
    root.option_add("*Font", ("TkDefaultFont", 10))
    root.option_add("*Menu.background", "#000000")
    root.option_add("*Menu.foreground", "#ffffff")
    root.option_add("*Menu.activeBackground", INK)
    root.option_add("*Menu.activeForeground", "#ffffff")
    root.option_add("*Text.background", CANVAS)
    root.option_add("*Text.foreground", INK)
    root.option_add("*Text.insertBackground", BLUE)
    root.option_add("*Text.selectBackground", "#cce4ff")
    root.option_add("*Button.background", CANVAS)
    root.option_add("*Button.foreground", BLUE)
    root.option_add("*Button.activeBackground", "#e8f2fc")
    root.option_add("*Button.activeForeground", BLUE_FOCUS)
    root.option_add("*Button.relief", "flat")
    root.option_add("*Button.borderWidth", 0)
    root.option_add("*Button.highlightThickness", 0)

    for name in ("TkDefaultFont", "TkTextFont", "TkMenuFont"):
        font.nametofont(name).configure(family="Segoe UI", size=10)
    font.nametofont("TkHeadingFont").configure(
        family="Segoe UI", size=11, weight="bold"
    )

    style = ttk.Style(root)
    style.theme_use("clam")
    style.configure(".", background=PARCHMENT, foreground=INK, font=("Segoe UI", 10))
    style.configure("TFrame", background=PARCHMENT)
    style.configure("TLabel", background=PARCHMENT, foreground=INK)
    style.configure(
        "TLabelframe",
        background=PARCHMENT,
        bordercolor=HAIRLINE,
        relief="flat",
        padding=10,
    )
    style.configure(
        "TLabelframe.Label",
        background=PARCHMENT,
        foreground=INK,
        font=("Segoe UI", 10, "bold"),
    )
    style.configure(
        "TButton",
        background=CANVAS,
        foreground=BLUE,
        bordercolor=HAIRLINE,
        padding=(14, 8),
        relief="flat",
        focusthickness=2,
        focuscolor=BLUE_FOCUS,
    )
    style.map(
        "TButton",
        background=[("pressed", "#e8f2fc"), ("active", PEARL), ("disabled", PARCHMENT)],
        foreground=[("disabled", "#7a7a7a"), ("pressed", BLUE_FOCUS)],
    )
    style.configure(
        "Accent.TButton",
        background=BLUE,
        foreground="#ffffff",
        bordercolor=BLUE,
        padding=(18, 9),
        font=("Segoe UI", 10),
    )
    style.map(
        "Accent.TButton",
        background=[("pressed", BLUE_FOCUS), ("active", BLUE_FOCUS)],
        foreground=[("disabled", "#cccccc")],
    )
    style.configure(
        "TEntry",
        fieldbackground=CANVAS,
        foreground=INK,
        insertcolor=BLUE,
        bordercolor=HAIRLINE,
        padding=(10, 7),
    )
    style.configure(
        "TCombobox",
        fieldbackground=CANVAS,
        background=CANVAS,
        foreground=INK,
        bordercolor=HAIRLINE,
        padding=(8, 6),
        arrowsize=12,
    )
    style.map(
        "TCombobox",
        fieldbackground=[("readonly", CANVAS)],
        foreground=[("readonly", INK)],
        selectbackground=[("readonly", "#cce4ff")],
    )
    style.configure(
        "Treeview",
        background=CANVAS,
        fieldbackground=CANVAS,
        foreground=INK,
        rowheight=28,
        bordercolor=HAIRLINE,
        relief="flat",
    )
    style.map(
        "Treeview",
        background=[("selected", BLUE)],
        foreground=[("selected", "#ffffff")],
    )
    style.configure(
        "Treeview.Heading",
        background=PARCHMENT,
        foreground=INK,
        font=("Segoe UI", 9, "bold"),
        padding=(8, 7),
        relief="flat",
    )
    style.map("Treeview.Heading", background=[("active", "#e8e8ed")])
    style.configure("TNotebook", background=PARCHMENT, borderwidth=0)
    style.configure(
        "TNotebook.Tab",
        background=PARCHMENT,
        foreground=INK,
        padding=(14, 9),
        borderwidth=0,
    )
    style.map(
        "TNotebook.Tab",
        background=[("selected", CANVAS), ("active", "#e8e8ed")],
        foreground=[("selected", BLUE)],
    )
    style.configure("TSeparator", background=HAIRLINE)
    style.configure(
        "Horizontal.TScale",
        background=PARCHMENT,
        troughcolor=HAIRLINE,
    )
    style.configure(
        "Vertical.TScrollbar",
        background="#d2d2d7",
        troughcolor=PARCHMENT,
        bordercolor=PARCHMENT,
        arrowcolor=INK,
    )
    style.configure(
        "Horizontal.TScrollbar",
        background="#d2d2d7",
        troughcolor=PARCHMENT,
        bordercolor=PARCHMENT,
        arrowcolor=INK,
    )

    return style
