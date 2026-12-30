"""Rounded CustomTkinter widgets that accept the same calls the app already made to ttk."""
from tkinter import ttk

import customtkinter as ctk

from .config import BURGUNDY, CREAM, GOLD, INK, PANEL

Label = ttk.Label
LINE, SOFT, HOVER = "#d8c9a8", "#eee5d3", "#e4d7bd"
FONT = ("Segoe UI", 12)


def _behind(master):
    """The color behind a widget, so rounded corners blend in."""
    try:
        return PANEL if str(master.cget("style")) == "Panel.TFrame" else CREAM
    except Exception:
        return CREAM


class Frame(ttk.Frame):
    """A plain ttk frame; the banner and panels also get a rounded card around them."""

    def __init__(self, master, style="TFrame", **kw):
        self.card = None
        if style in ("Banner.TFrame", "Panel.TFrame"):
            color = BURGUNDY if style == "Banner.TFrame" else PANEL
            self.card = ctk.CTkFrame(master, fg_color=color, bg_color=_behind(master), corner_radius=14,
                                     border_width=1, border_color=color if color == BURGUNDY else LINE)
            # a panel inside a panel stays flat
            if _behind(master) == PANEL:
                self.card.configure(border_width=0)
        super().__init__(self.card or master, style=style, **kw)
        if self.card:
            super().pack(fill="both", expand=True, padx=6, pady=6)

    def grid(self, **kw):
        self.card.grid(**kw) if self.card else super().grid(**kw)

    def pack(self, **kw):
        self.card.pack(**kw) if self.card else super().pack(**kw)


class _Config:
    def config(self, **kw):
        self.configure(**kw)


class Button(_Config, ctk.CTkButton):
    def __init__(self, master, style="", width=0, **kw):
        gold = style == "Gold.TButton"
        super().__init__(master, width=width * 10 if width else 40, height=34 if gold else 30, corner_radius=15,
                         fg_color=GOLD if gold else SOFT, hover_color="#d8b33c" if gold else HOVER,
                         text_color=BURGUNDY, text_color_disabled="#a99d8c", bg_color=_behind(master),
                         font=("Segoe UI Semibold", 13 if gold else 12), **kw)


class Entry(_Config, ctk.CTkEntry):
    def __init__(self, master, width=0, **kw):
        super().__init__(master, width=width * 10 if width else 140, height=30, corner_radius=10, border_width=1,
                         border_color=LINE, fg_color=PANEL, text_color=INK, bg_color=_behind(master),
                         font=FONT, **kw)


class Combobox(_Config, ctk.CTkComboBox):
    def __init__(self, master, **kw):
        super().__init__(master, values=[], height=30, corner_radius=10, border_width=1, border_color=LINE,
                         fg_color=PANEL, button_color=SOFT, button_hover_color=HOVER, text_color=INK,
                         dropdown_fg_color=PANEL, dropdown_text_color=INK, dropdown_hover_color=HOVER,
                         bg_color=_behind(master), font=FONT, **kw)

    def __setitem__(self, key, value):
        self.configure(**{key: list(value)})


class Checkbutton(_Config, ctk.CTkCheckBox):
    def __init__(self, master, **kw):
        super().__init__(master, onvalue=True, offvalue=False, checkbox_width=18, checkbox_height=18,
                         corner_radius=6, border_width=2, fg_color=BURGUNDY, hover_color=GOLD, border_color=LINE,
                         text_color=INK, bg_color=_behind(master), font=FONT, **kw)


class Radiobutton(_Config, ctk.CTkRadioButton):
    def __init__(self, master, **kw):
        super().__init__(master, width=40, radiobutton_width=18, radiobutton_height=18, fg_color=BURGUNDY,
                         hover_color=GOLD, border_color=LINE, text_color=INK, bg_color=_behind(master),
                         font=FONT, **kw)


class Progressbar(ctk.CTkProgressBar):
    def __init__(self, master, maximum=100, style=""):
        super().__init__(master, height=12, corner_radius=6, fg_color="#e9dfc7", progress_color=GOLD,
                         bg_color=_behind(master))
        self.maximum = maximum
        self.set(0)

    def __setitem__(self, key, value):
        if key == "value":
            self.set(max(0, min(1, value / self.maximum)))


class Scrollbar(ctk.CTkScrollbar):
    def __init__(self, master, command=None):
        super().__init__(master, command=command, width=14, height=10, fg_color=PANEL, button_color=LINE,
                         button_hover_color=GOLD, bg_color=PANEL)


class Spinbox(ctk.CTkSegmentedButton):
    """A row of rounded choices (1 to 5) in place of the little arrow box."""

    def __init__(self, master, from_, to, textvariable, **_ignored):
        super().__init__(master, values=[str(n) for n in range(from_, to + 1)], height=28, corner_radius=12,
                         fg_color=SOFT, selected_color=GOLD, selected_hover_color=GOLD, unselected_color=SOFT,
                         unselected_hover_color=HOVER, text_color=BURGUNDY, bg_color=_behind(master),
                         command=lambda v: textvariable.set(int(v)))
        self.set(str(textvariable.get()))
        textvariable.trace_add("write", lambda *_: self.set(str(textvariable.get())))


class Scale(ctk.CTkSlider):
    def __init__(self, master, from_, to, resolution, variable, command=None, length=260, **_ignored):
        super().__init__(master, from_=from_, to=to, number_of_steps=round((to - from_) / resolution),
                         variable=variable, command=command, width=length, height=18, fg_color="#e9dfc7",
                         progress_color=GOLD, button_color=BURGUNDY, button_hover_color="#7a2a33",
                         bg_color=_behind(master))
