"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'Meeting HUD': 'Meeting HUD for Among Us.',
    'Task Tracker': 'Preset Task Tracker on the Among Us page.',
    'Vent Notes': 'Vent Notes for Among Us.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# page-mbs4-dc487c
