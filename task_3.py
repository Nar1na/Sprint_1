world_champions = {
    2002: 'Бразилия',
    2006: 'Италия',
    2010: 'Испания',
    2014: 'Германия',
    2018: 'Франция',
}

world_champions[2022] = 'Аргентина'

for year, country in world_champions.items():
    print(f"{year} - {country}")


country = 'Италия'

for value in world_champions.values():
    if country == value:
        print(f"{country} cтановилась чемпионом мира по футболу в 21 веке!")
        break
else:
    print(f"{country} не выигрывала чемпионат мира по футболу в 21 веке.")
