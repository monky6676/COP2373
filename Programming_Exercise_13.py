import sqlite3
import random
import matplotlib.pyplot as plt

#Database Name
Database = "Population_CI.db"

#Database Information of each city and population
cities = {
    "Tampa": 713554,
    "Orlando": 333888,
    "Sarasota": 58458,
    "Brandon": 114626,
    "Odessa": 8381,
    "Lutz": 27106,
    "Lakewood Ranch": 43945,
    "Sun City Center": 335548,
    "Ruskin": 29834,
    "Parrish": 43855,
}

#Year start & Ends after 20 years
Start_Year = 2026
End_After_Year = 20


#Crate Tables for Database
def create_database():

    connection = sqlite3.connect(Database)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Population (
            city TEXT,
            year INTEGER,
            population INTEGER,
            UNIQUE (city, year)
        )
    """)
    connection.commit()
    connection.close()

    print("Population Database Created")


#Simulate growth & decline of Population
def simulate_population():

    connection = sqlite3.connect(Database)
    cursor = connection.cursor()

#Clears last populations data and generates new data
    cursor.execute("DELETE FROM Population")

    for city, starting_population in cities.items():

        population = starting_population

        cursor.execute("""  
            INSERT INTO Population (city, year, population)
            VALUES (?, ?, ?)
        """, (city, Start_Year, population))

#Creates population data for each year & creates random growths and declines
        for year in range(Start_Year + 1,
                          Start_Year + End_After_Year + 1):

            growth_rate = random.uniform(-0.05, 0.05)

            population = round(
                population * (1 + growth_rate)
            )

#Inserts new population data into database
            cursor.execute("""  
                INSERT INTO Population (city, year, population)
                VALUES (?, ?, ?)
            """, (city, year, population))

    connection.commit()
    connection.close()

    print("Population Simulation Completed")



#Displays Cities to Select from
def display_cities():

    print("Florida Local Cities Database")

#Numbers cities starting 1 to 10
    for number, city in enumerate(cities.keys(), start=1):
        print(f"{number}. {city}")

#Exit
    print("0. Exit")


#Gets graph information so it can be used for the graph
def plot_Population(city):

    connection = sqlite3.connect(Database)
    cursor = connection.cursor()

    cursor.execute("""  
        SELECT year, population
        FROM Population
        WHERE city = ?
        ORDER BY year 
    """, (city,))

    results = cursor.fetchall()

    connection.close()

#If data not found gives an error
    if not results:
        print("Sorry no data found")
        return

#Separates year and population values into different lists
    years = [row[0] for row in results]
    populations = [row[1] for row in results]

#Creates graph with specified figures, colors, and markers
    plt.figure(figsize=(10,10))

    plt.plot(
        years,
        populations,
        color="blue",
        marker="o",
        linewidth=2,
        label="Population"
    )

    for i in range(1, len(years)):

        if populations[i] >= populations[i-1]:
            color = "green"
        else:
            color = "red"

        plt.plot(
            years[i-1:i+1],
            populations[i-1:i+1],
            color=color,
            linewidth=2,
        )

#Adds titles and labels
    plt.title(
        f"Population vs Year: {city}",
        fontsize=16
    )

    plt.xlabel("Year", fontsize=12)
    plt.ylabel("Population", fontsize=12)

    plt.xticks(rotation=45)

    plt.grid(True, linestyle="-", alpha=0.3)

    plt.legend()

    plt.tight_layout()

    plt.show()


#Allows user to select what city they want to view and show its graph
def city_selection():

#Loops until 0 is selected to exit
    while True:

#Displays all city
        display_cities()

        try:

            choice = int(input("\n Please Choose a City (0-10): "))

            if choice == 0:

                print("Exiting")

                break

            city_list = list(cities.keys())

            if 1 <= choice <= len(city_list):

                selected_city = city_list[choice - 1]

                print(
                    f"\nSelected City: {selected_city}")

                plot_Population(selected_city)

#Corrects users incorrect input
            else:

                print("Please Enter a Valid Choice")

        except ValueError:

            print("Please Enter a Valid Choice")

#Main function
def main():

#Creates database, simulates population data, and gives the city selection menu
    create_database()

    simulate_population()

    city_selection()

if __name__ == "__main__":
    main()