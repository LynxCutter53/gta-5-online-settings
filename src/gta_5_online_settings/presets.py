"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'Money Notes': 'Money Notes for GTA 5 Online.',
    'Menu Toggles': 'Menu Toggles for GTA 5 Online.',
    'Business Planner ytj': 'Business Planner ytj for GTA 5 Online.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# brv7-e17b
