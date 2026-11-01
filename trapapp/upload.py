"""File-name check for uploaded lists."""
import unicodedata


def safe_name(name):
    # Refuse any name that holds a format character: they can reorder what a person sees.
    return not any(unicodedata.category(c) == "Cf" for c in name)
