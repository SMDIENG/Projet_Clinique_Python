def demander_non_vide(message):
    val = ""
    while val.strip() == "":
        val = input(message)
    return val
