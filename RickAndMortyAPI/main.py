
import requests
import json
from collections import Counter
import matplotlib.pyplot as plt

BASE_URL = "https://rickandmortyapi.com/api"

# API-den melumat alma funksiyasi
def get_data(endpoint, params=None):

    url = f"{BASE_URL}/{endpoint}"

    try:
        response = requests.get(url, params=params, timeout=15)

        response.raise_for_status()

        return response.json()

    except requests.exceptions.HTTPError as e:
        print("HTTP xetasi:", e)

    except requests.exceptions.ConnectionError:
        print("Internet ve ya server baglantisi yoxdur.")

    except requests.exceptions.Timeout:
        print("Sorqunun vaxti bitdi.")

    except requests.exceptions.RequestException as e:
        print("Xeta:", e)

    return None


# API melumatlarini JSON faylinda saxlamaq
def save_data_to_json():

    print("\n--- JSON FAYLINA YAZMA ---")
    print("1. Personajlar")
    print("2. Mekanlar")
    print("3. Epizodlar")

    choice = input("Seciminizi daxil edin: ")

    options = {
        "1": ("character", "characters.json"),
        "2": ("location", "locations.json"),
        "3": ("episode", "episodes.json")
    }

    if choice not in options:
        print("Yanlis secim!")
        return

    endpoint, filename = options[choice]

    data = get_data(endpoint)

    if data:

        with open(filename, "w", encoding="utf-8") as file:

            json.dump(
                data["results"],
                file,
                ensure_ascii=False,
                indent=4
            )

        print(f"\nMelumatlar {filename} faylina yazildi!")
        print("Saxlanilan melumat sayi:", len(data["results"]))




# JSON faylindan melumatlari oxumaq
def load_characters():

    try:
        with open("characters.json", "r", encoding="utf-8") as file:
            data = json.load(file)

        return data

    except FileNotFoundError:
        print("characters.json fayli tapilmadi!")
        print("Evvelce 6-ci secimle melumatlari saxlayin.")
        return None



# Yalniz yasayan personajlari goster
def filter_alive():

    characters = load_characters()

    if characters is None:
        return

    alive = [
        character for character in characters
        if character["status"] == "Alive"
    ]

    print("\n--- YASAYAN PERSONAJLAR ---")
    print("Yasayan personajlarin sayi:", len(alive))

    for character in alive:
        print("-", character["name"])


# Personajlarin novlerine gore statistikasi
def species_statistics():

    characters = load_characters()

    if characters is None:
        return

    species = Counter(
        character["species"] for character in characters
    )

    print("\n--- NOVLERE GORE STATISTIKA ---")

    for name, count in species.most_common():
        print(f"{name}: {count} personaj")

    print("\nUmumi personaj sayi:", len(characters))


# Olmus personajlari goster
def filter_dead():

    characters = load_characters()

    if characters is None:
        return

    dead = [
        character for character in characters
        if character["status"] == "Dead"
    ]

    print("\n--- OLMUS PERSONAJLAR ---")
    print("Olmus personajlarin sayi:", len(dead))

    for character in dead:
        print("-", character["name"])





# API-den butun personajlari elde etmek
def get_all_characters():

    all_characters = []
    page = 1

    while True:

        data = get_data("character", {"page": page})

        if data is None:
            break

        all_characters.extend(data["results"])

        print(f"{page}-ci sehife yuklendi.")

        if data["info"]["next"] is None:
            break

        page += 1

    print("\nUmumi elde edilen personaj sayi:",
          len(all_characters))

    return all_characters


# Butun personajlari JSON faylinda saxlamaq
def save_all_characters():

    characters = get_all_characters()

    if characters:

        with open("all_characters.json", "w",
                  encoding="utf-8") as file:

            json.dump(
                characters,
                file,
                ensure_ascii=False,
                indent=4
            )

        print("Butun personajlar all_characters.json faylina yazildi!")




# Butun personajlari JSON faylindan oxumaq
def load_all_characters():

    try:
        with open("all_characters.json", "r",
                  encoding="utf-8") as file:

            return json.load(file)

    except FileNotFoundError:
        print("all_characters.json tapilmadi!")
        print("Evvelce 10-cu secimi ise salin.")
        return None




# Butun personajlarin umumi statistikasi
def general_statistics():

    characters = load_all_characters()

    if characters is None:
        return

    total = len(characters)

    alive = sum(1 for c in characters if c["status"] == "Alive")
    dead = sum(1 for c in characters if c["status"] == "Dead")
    unknown = sum(1 for c in characters if c["status"] == "unknown")

    print("\n--- U M U M I  S T A T I S T I K A ---")

    print("Umumi personaj sayi:", total)
    print("Yasayan personajlar:", alive)
    print("Olmus personajlar:", dead)
    print("Statusu bilinmeyenler:", unknown)

    if total > 0:
        print("Yasayanlarin faizi:", round(alive / total * 100, 2), "%")
        print("Olmuslerin faizi:", round(dead / total * 100, 2), "%")



# Butun personajlarin novlere gore analizi
def all_species_statistics():

    characters = load_all_characters()

    if characters is None:
        return

    species = Counter(c["species"] for c in characters)

    print("\n--- NOVLERE GORE ANALIZ ---")

    for name, count in species.most_common():

        percentage = round(count / len(characters) * 100, 2)

        print(f"{name}: {count} personaj ({percentage}%)")


# Status ve nov uzre qruplasdirma
def status_species_analysis():

    characters = load_all_characters()

    if characters is None:
        return

    print("\n--- STATUS VE NOV ANALIZI ---")

    for species in sorted(set(c["species"] for c in characters)):

        group = [c for c in characters if c["species"] == species]

        alive = sum(1 for c in group if c["status"] == "Alive")
        dead = sum(1 for c in group if c["status"] == "Dead")
        unknown = sum(1 for c in group if c["status"] == "unknown")

        print(f"\nNov: {species}")
        print("Umumi:", len(group))
        print("Alive:", alive)
        print("Dead:", dead)
        print("Unknown:", unknown)





# Personajlarin statusuna gore diaqram
def status_chart():

    characters = load_all_characters()

    if characters is None:
        return

    statuses = Counter(c["status"] for c in characters)

    labels = list(statuses.keys())
    values = list(statuses.values())

    plt.figure(figsize=(8, 6))

    plt.bar(labels, values)

    plt.title("Personajlarin statusuna gore statistikasi")
    plt.xlabel("Status")
    plt.ylabel("Personaj sayi")

    plt.tight_layout()
    plt.savefig("status_chart.png")
    plt.show()



# Personajlarin novlerine gore diaqram
def species_chart():

    characters = load_all_characters()

    if characters is None:
        return

    species = Counter(c["species"] for c in characters)

    labels = list(species.keys())
    values = list(species.values())

    plt.figure(figsize=(10, 7))

    plt.pie(
        values,
        labels=labels,
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Personajlarin novlere gore bolgusu")

    plt.tight_layout()
    plt.savefig("species_chart.png")
    plt.show()


















# 1. Personajlari elde etmek
def get_characters():

    data = get_data("character")

    if data:
        print("\n--- PERSONAJLAR ---")

        print("Umumi personaj sayi:", data["info"]["count"])

        for character in data["results"][:10]:

            print("\nAd:", character["name"])
            print("Status:", character["status"])
            print("Nov:", character["species"])
            print("Cins:", character["gender"])
            print("Yasayis yeri:", character["location"]["name"])

# 2. Ada gore personaj axtarmaq
def search_character():

    name = input("Axtarilan personajin adini daxil edin: ")

    data = get_data("character", {"name": name})

    if data and data["results"]:

        print("\n--- AXTARIS NETICESI ---")

        for character in data["results"]:

            print("\nAd:", character["name"])
            print("Status:", character["status"])
            print("Nov:", character["species"])
            print("Cins:", character["gender"])

    elif data:
        print("Bu adda personaj tapilmadi.")

# 3. Mekanlari elde etmek
def get_locations():

    data = get_data("location")

    if data:
        print("\n--- MEKANLAR ---")

        print("Umumi mekan sayi:", data["info"]["count"])

        for location in data["results"][:10]:

            print("\nMekan:", location["name"])
            print("Nov:", location["type"])
            print("Olcu:", location["dimension"])
            print("Sakinlerin sayi:", len(location["residents"]))

# 4. Epizodlari elde etmek
def get_episodes():

    data = get_data("episode")

    if data:
        print("\n--- EPIZODLAR ---")

        print("Umumi epizod sayi:", data["info"]["count"])

        for episode in data["results"][:10]:

            print("\nEpizod:", episode["name"])
            print("Kod:", episode["episode"])
            print("Yayim tarixi:", episode["air_date"])
            print("Personaj sayi:", len(episode["characters"]))

# 5. ID ile konkret personaj
def get_character_by_id():

    try:
        character_id = int(input("Personajin ID-sini daxil edin: "))

        data = get_data(f"character/{character_id}")

        if data:

            print("\n--- PERSONAJ MELUMATLARI ---")
            print("Ad:", data["name"])
            print("Status:", data["status"])
            print("Nov:", data["species"])
            print("Cins:", data["gender"])
            print("Menşə:", data["origin"]["name"])
            print("Mekan:", data["location"]["name"])
            print("Sekil:", data["image"])

    except ValueError:
        print("ID yalniz reqem olmalidir.")

# Esas menyu
def main():

    while True:

        print("\n================================")
        print("       RICK AND MORTY API")
        print("================================")

        print("1. Personajlari goster")
        print("2. Personaj axtar")
        print("3. Mekanlari goster")
        print("4. Epizodlari goster")
        print("5. ID ile personaj tap")
        print("6. Melumatlari JSON faylinda saxla")
        print("7. Yasayan personajlari goster")
        print("8. Olmus personajlari goster")
        print("9. Novlere gore statistika")
        print("10. Butun personajlari yukle")
        print("11. Umumi statistika")
        print("12. Novlere gore genis analiz")
        print("13. Status ve nov uzre analiz")
        print("14. Status diaqrami")
        print("15. Novler uzre diaqram")
        print("0. Proqramdan cix")

        choice = input("\nSeciminizi daxil edin: ")

        if choice == "1":
            get_characters()

        elif choice == "2":
            search_character()

        elif choice == "3":
            get_locations()

        elif choice == "4":
            get_episodes()

        elif choice == "5":
            get_character_by_id()

        elif choice == "6":
            save_data_to_json()
        elif choice == "7":
            filter_alive()

        elif choice == "8":
            filter_dead()

        elif choice == "9":
            species_statistics()
        elif choice == "10":
            save_all_characters()
        elif choice == "11":
            general_statistics()

        elif choice == "12":
            all_species_statistics()

        elif choice == "13":
            status_species_analysis()
        elif choice == "14":
            status_chart()

        elif choice == "15":
            species_chart()

        elif choice == "0":
            print("Proqramdan cixildi!")
            break

        else:
            print("Yanlis secim! Yeniden cehd edin.")

if __name__ == "__main__":
    main()