def city_function(city, country, population="None"):
    """返回一个格式为city，country的字符串"""
    if population == "None":
        return f"{city.title()}, {country.title()}"
    else:
        return f"{city.title()}, {country.title()} - population {int(population.removeprefix('population='))}"
