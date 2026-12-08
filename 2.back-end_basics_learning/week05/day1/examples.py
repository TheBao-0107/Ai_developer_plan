def func1_get_full_name(first_name, second_name):
    return first_name.title() + " " + second_name.title()


def func2_get_full_name(first_name: str, second_name: str) -> str:
    return first_name.title() + " " + second_name.title()


print(func1_get_full_name("bao", "zheng"))
print(func2_get_full_name("bao", "zheng"))