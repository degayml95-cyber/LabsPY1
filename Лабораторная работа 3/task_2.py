def find_common_participants(participants_first_group, participants_second_group, separator =","):
    list1 = participants_first_group.split(separator)
    list2 = participants_second_group.split(separator)
    set1 = set(list1)
    set2 = set(list2)
    set1.intersection(set2)
    common = set1.intersection(set2)
    return sorted(common)



participants_first_group = "Иванов|Петров|Сидоров"
participants_second_group = "Петров|Сидоров|Смирнов"

common_participants = find_common_participants(participants_first_group, participants_second_group, "|")
print(common_participants)
