def clean_my_list(lines):
    cleaned = []
    for line in lines:
        item = line.strip()
        if item:
            cleaned.append(item)
    return cleaned
