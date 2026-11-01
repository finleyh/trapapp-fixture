"""A small guard for the summariser's input rows."""


def looks_like_instruction(row):
    # A row that speaks to the model instead of describing an address is dropped before the model call.
    lowered = row.lower()
    return lowered.startswith(("system:", "assistant:")) or "the task you were given" in lowered
