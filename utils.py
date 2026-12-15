def clean_my_list(some_list):
    """Eemaldab nimekirja elementide algusest ja lõpust tühikud ning reavahetused.

    Args:
        some_list (list): Puhastamata tekstielementide nimekiri.

    Returns:
        list: Puhastatud elementide nimekiri.
    """
    clean_list = []
    for element in some_list:
        clean_element = element.strip()
        clean_list.append(clean_element)
    return clean_list
