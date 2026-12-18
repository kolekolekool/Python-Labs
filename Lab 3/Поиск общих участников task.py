def find_common_participants(group1, group2, separator=","):
    first_group = group1.split(separator)
    second_group = group2.split(separator)
    common_participants = set(first_group) & set(second_group)
    return sorted(common_participants)


participants_first_group = "Иванов|Петров|Сидоров"
participants_second_group = "Петров|Сидоров|Смирнов"

print(find_common_participants(participants_first_group, participants_second_group, "|"))
