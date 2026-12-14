import matplotlib.pyplot as plt

def main_func(collection, filename):
    result_list = []
    unique_concepts = set(collection)

    for concept in unique_concepts:
        result_list.append([concept, collection.count(concept)])
    sorted_result_list = sorted(result_list, reverse=True, key=lambda pair: pair[-1])
    print("С повторением:", *sorted_result_list, sep="\n")
    print(f"Уникальные: {len(unique_concepts)}/{len(collection)} шт.\n{unique_concepts}")
    print()

    for cnt_place in range(len(unique_concepts)):
        sorted_result_list[cnt_place].append(cnt_place + 1)

    ranks = [trio[-1] for trio in sorted_result_list]
    quantity = [trio[1] for trio in sorted_result_list]
    kernel = [[], []]
    for ind in range(len(ranks)):
        if quantity[ind] >= ranks[ind]:
            kernel[0].append(ranks[ind])
            kernel[1].append(quantity[ind])

    plt.figure(figsize=(10, 6))
    plt.plot(ranks, quantity, marker="o", linestyle="-", color="royalblue", linewidth=2)
    plt.plot([0, quantity[0]], [0, quantity[0]], marker=None, linestyle="--", color="black", linewidth=2)
    plt.plot(kernel[0], kernel[1], marker="o", linestyle="", color="red", markersize=9)
    plt.title(f"Распределение концептов ({filename})")
    plt.xlabel("Ранг концепта")
    plt.ylabel("Количество повторений")
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.show()


list_names_of_files = [
    "Сон_цель",
    "Сон_источник",
    "Расстрел_цель",
    "Расстрел_источник",
    "Сновиденье_цель",
    "Сновиденье_источник",
    "Сирень_цель",
    "Сирень_источник",
    "Для-странствия_цель",
    "Для-странствия_источник"
]
gen_database_target = []
gen_database_source = []
for name_of_file in list_names_of_files:
    print(name_of_file)
    with open(name_of_file + ".txt", "r", encoding="utf-8") as file:
        database = [x.strip("\n") for x in file.readlines()]
    for concept in database:
        if name_of_file[name_of_file.index("_") + 1] == "ц":
            gen_database_target.append(concept)
        elif name_of_file[name_of_file.index("_") + 1] == "и":
            gen_database_source.append(concept)
    main_func(database, name_of_file)
main_func(gen_database_target, "Генеральная-совокупность_цель")
main_func(gen_database_source, "Генеральная-совокупность_источник")