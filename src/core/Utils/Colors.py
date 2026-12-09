def hexColor(value):
    value = value.lstrip("#")

    if len(value) == 6:
        value += "ff"

    return tuple(
        int(value[i:i+2], 16) / 255
        for i in range(0, 8, 2)
    )

