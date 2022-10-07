import json
import requests
from bs4 import BeautifulSoup
import colorama
from color_print import color_print, RED, GREEN, YELLOW, CYAN

colorama.init()  # Colorama lets the coloring work in cmd for windows

# Global Functions
def getHTMLdocument(url):
    response = requests.get(url)
    return response.text


def sort_by_population(data, reversed=True):
    def sort_pop(data):
        return float(data[1])

    return sorted(
        [(country_data["name"], country_data["pop2022"]) for country_data in data],
        key=sort_pop,
        reverse=reversed,
    )


def print_country_data(data_obj):
    color_print("\n" + "-" * 15 + data_obj["name"].upper() + "-" * 15 + "\n", GREEN)
    for prop, value in sorted(data_obj.items()):

        color_print(f"-{prop} : ", YELLOW, end="")
        if prop == "pop2021" or prop == "pop2022":
            color_print(f"{int(value*1000):,}", GREEN)
        else:
            color_print(f"{value}", GREEN)
    color_print("\n" + "-" * 15 + data_obj["name"].upper() + "-" * 15 + "\n", GREEN)


# Global Vars
URL = "https://worldpopulationreview.com/countries"
run = True

# Fetch Data
try:
    html_document = getHTMLdocument(URL)
except Exception:
    run = False
    html_document = ""
    print("Something went wrong, couldn't fetch data")

# Parse Data Using BeautifulSoup And Retrieve All Data
soup = BeautifulSoup(html_document, "html.parser")
script_data = soup.find_all("script", id="__NEXT_DATA__")
if script_data:
    all_data = json.loads(str(script_data[0].text))
else:
    color_print("Error, data not found", RED)
    run = False

# Check For Target Data Presence
try:
    data = all_data["props"]["pageProps"]["data"]
except TypeError:
    print("Couldn't find path to data")
    run = False

# Removing Fake Country
data.pop([i for i, x in enumerate(data) if x["name"].lower() == "israel"][0])

# Welcome Print
color_print("\nWelcome to the population retriever:", GREEN)
color_print('Press "q" to quit at anytime.', YELLOW)
color_print("-" * 30 + "\n", YELLOW)
color_print("-" * 30, CYAN)
color_print("OPTIONS:", CYAN)
color_print("1-View all countries' names.", CYAN)
color_print("2-View countries' population in ascending order.", CYAN)
color_print("3-View countries' population in descending order.", CYAN)
color_print("4-Get individual country specifications.", CYAN)
color_print("q-Quit", CYAN)
color_print("-" * 30 + "\n", CYAN)


# Main Loop
while run:
    OPTIONS = ["1", "2", "3", "4", "q"]

    option_selected = input("Please select an option:> ").lower()

    # Check For Invalid Input:
    if option_selected not in OPTIONS:
        color_print("Invalid input, please select a valid option", RED)
        continue

    # Check If Quit
    if option_selected == "q":
        break

    # Handle Option 1
    if option_selected == "1":
        for i, country_name in enumerate(
            sorted([country_data["name"] for country_data in data])
        ):
            color_print(f"{i+1}-{country_name}", YELLOW)

    # Handle Options 2 & 3
    if option_selected == "2" or option_selected == "3":
        reversed = option_selected == "2"
        for i, (name, population) in enumerate(sort_by_population(data, reversed)):
            color_print(f"{i+1}-{name} : ", YELLOW, end="")
            color_print(int(population * 1000), GREEN)

    # Handle Option 4
    if option_selected == "4":
        run_4 = True
        while run_4:
            inputed_country = input("Please type country name or acronym:> ").lower()
            inputed_country_len = len(inputed_country)

            # Check If Quit
            if inputed_country == "q":
                run = False
                break

            # Check For Matching Country Name And Retrieve Data
            country_data = [
                x
                for x in data
                if x["name"].lower() == inputed_country
                or x["cca2"].lower() == inputed_country
                or x["cca3"].lower() == inputed_country
            ]

            # Print Country Data if Found
            if country_data:
                print_country_data(country_data[0])

            # Offer Alternative Options If Country Name Doesn't match
            else:
                possible_intended_countries = [
                    x["name"] for x in data if inputed_country in x["name"].lower()
                ]

                # If No Alternative Options Found
                if not possible_intended_countries:
                    print("No country or matching phrase found")
                    continue
                possible_intended_countries_len = len(possible_intended_countries)

                # If Alternative Options Were Found
                for i, country_name in enumerate(possible_intended_countries):
                    try:
                        ind = country_name.index(inputed_country)
                    except ValueError:
                        ind = country_name.index(inputed_country.capitalize())
                    color_print(f"{i+1}-{country_name[:ind]}", YELLOW, end="")
                    color_print(
                        country_name[ind : ind + inputed_country_len], GREEN, end=""
                    )
                    color_print(country_name[ind + inputed_country_len :], YELLOW)
                color_print(f"{possible_intended_countries_len+1}-<<BACK", YELLOW)
                color_print(
                    f"Country not found, if the country appears above please type in it's number, or type {possible_intended_countries_len+1} to go back",
                    RED,
                )

                # Alternative Options Selection
                while True:
                    alternate_country = input("(number):>").lower()

                    # Check If Quit
                    if alternate_country == "q":
                        run = False
                        run_4 = False
                        break

                    # Check If Valid Input And Print Out Data
                    if alternate_country.isnumeric() and int(
                        alternate_country
                    ) in range(1, possible_intended_countries_len + 2):

                        # Check If Go Back Option Selected
                        if (
                            int(alternate_country)
                            == possible_intended_countries_len + 1
                        ):
                            break

                        # Print Country Data
                        country_data = [
                            x
                            for x in data
                            if x["name"].lower()
                            == possible_intended_countries[
                                int(alternate_country) - 1
                            ].lower()
                        ]
                        print_country_data(country_data[0])
                        break

                    else:
                        print("Input invalid")
