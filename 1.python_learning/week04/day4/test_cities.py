from city_functions import city_function


def test_city_country():
    assert city_function("santiago", "chile") == "Santiago, Chile"


def test_city_country_population():
    assert (
        city_function("santiago", "chile", "population=5000000")
        == "Santiago, Chile - population 5000000"
    )
