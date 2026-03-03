import time
import sys
major_countries = ["United States", "Russia", "China", "Brazil", "France", "Germany", "United Kingdom", "Canada", "Japan"]
minor_countries = ["Italy", "New Zealand", "Thailand", "South Africa", "Mozambique", "Argentina", "Peru", "El Salvador", " Cuba", "Denmark", "Ukraine", "Vietnam", "Mongolia"]
#Variables required for the game to start
turn = 1
player_resources = []
#Buildings-----------------------------------------------
class PlayerStats:
    def __init__(self):
        self.playermoney = 25000
        self.gdp_ratio_to_trade = 0.3
        self.gdp_domestic = 0.7
        self.starting_max_build_limit = 5
        self.base_pop_growth = 0.03
        self.playerpop_growth = self.base_pop_growth
        self.playertradeEF = 0.20
        self.playerbuild_limit = 5
        self.playerbuildings = 0
        self.playerproduction_slots = 10
        self.playerproduction_allocation = 0
        self.industry_investment_multiplier = 1.0
        self.food_investment_multiplier = 1.0
    def Viewstats(self):
        print(f"Money💸: {self.playermoney}")
        print("Gross Revenue:")
        print(f"Population Growth Rate👨‍👩‍👧‍👦 :{self.playerpop_growth}")
        print(f"Build Limit🏗️: {self.playerbuildings}/{self.playerbuild_limit}")
        print(f"Factory produciton slots avalible🪛:{self.playerproduction_slots - self.playerproduction_allocation}")
class Buildings:
    def __init__(self, name, cost, stats: PlayerStats):
        self.name = name
        self.cost = cost
        self.stats = stats 


    def information(self):
        print(f"The selected building name is {self.name} and the cost is {self.cost}")


    def build_farm(self):
        if self.stats.playermoney >= self.cost and self.stats.playerbuildings < self.stats.playerbuild_limit:
            self.stats.playermoney -= self.cost
            self.stats.playerbuildings += 1
            self.stats.playerpop_growth = self.stats.playerpop_growth + 0.03
            print(f"The population growth from placing down a {self.name} has now increased to {self.stats.playerpop_growth}")
        elif self.stats.playerbuild_limit <= self.stats.playerbuildings:
            print("Not enough build plots❌")
        else:
            print("Not enough money❌")


    def build_highway(self):
        if self.stats.playermoney >= self.cost and self.stats.playerbuildings < self.stats.playerbuild_limit:
            self.stats.playermoney -= self.cost
            self.stats.playerbuildings += 1
            self.stats.playertradeEF = self.stats.playertradeEF + 0.05
            print(f"The trade efficientcy of the nation from placing down a {self.name} has now increased to {self.stats.playertradeEF}")
        elif self.stats.playerbuild_limit <= self.stats.playerbuildings:
            print("Not enough build plots❌")
        else:
            print("Not enough money❌")
    
    
    def build_factory(self):
        if self.stats.playermoney >= self.cost and self.stats.playerbuildings < self.stats.playerbuild_limit:
            self.stats.playermoney -= self.cost
            self.stats.playerbuildings += 1
            self.stats.playerproduction_slots = self.stats.playerproduction_slots + 2
            print(f"The maximum production slots of the nation has increased by 2 and is now {self.stats.playerproduction_slots}")
        elif self.stats.playerbuild_limit <= self.stats.playerbuildings:
            print("Not enough build plots❌")
    
  
    def build_infrastructure(self):
        if self.stats.playermoney >= self.cost:
            self.stats.playermoney -= self.cost
            self.stats.playerbuild_limit = self.stats.playerbuild_limit + 1
            print(f"The build limit of the nation has increased by 1 and is now {self.stats.playerbuild_limit}")
        else:
            print("Not enough money❌")
        
    
    def get_money(self):
        return self.stats.playermoney

    
    def get_build_limit(self):
        return self.stats.playerbuild_limit

    
    def get_buildings_count(self):
        return self.stats.playerbuildings

# Resources class fixed
class Resources:
    def __init__(self, name, earning, typ, stats: PlayerStats):
        self.name = name
        self.stats = stats
        self.earning = earning
        self.typ = typ
        self.production_amount = 0
        self.allocated_production = 0  # fixed

    def raw_resourcetype(self):
        if self.typ == "Raw":
            print(f"{self.name} is a Raw Resource: {self.earning}$💰")

    def manu_resourcetype(self):
        if self.typ == "Manu": 
            print(f"{self.name} is a manufactured Resource: {self.earning}$💰")
            
    def manage_production(self):
        print(f"Managing {self.name} production👨‍💼:")
        if self.stats.playerproduction_allocation < self.stats.playerproduction_slots:
            production_manage_desired = input(f"Would you like to (add 1) or (remove 2) production to {self.name}:")
            if production_manage_desired == "1":
                add_amount = int(input(f"How much {self.name} would you like to produce❓:"))
                if add_amount <= self.stats.playerproduction_slots - self.stats.playerproduction_allocation:
                    self.allocated_production += add_amount
                    self.stats.playerproduction_allocation += add_amount
                    print(f"Succes! {self.name} now has {self.allocated_production} production slots allocated to it")
                else:
                    print("Not enough production slots available❌")
            elif production_manage_desired == "2":
                remove_amount = int(input(f"How much {self.name} production would you like to remove❓:"))
                if remove_amount <= self.allocated_production:
                    self.allocated_production -= remove_amount
                    self.stats.playerproduction_allocation -= remove_amount
                    print(f"Succes! {self.name} now has {self.allocated_production} production slots allocated to it")
                else:
                    print("Cannot go into the negatives❌")
            else:
                print("Invalid choice❌")
        else:
            print("Not enough production slots available❌")

    def apply_turn_earnings(self):
        earned = self.allocated_production * self.earning
        self.stats.playermoney += earned
        print(f"{self.name} produced {self.allocated_production} units → +{earned}$💰")
class Population:
    def __init__(self,name,  revenue, cost_living, population, happiness, tax, weariness, tolerance,  stats: PlayerStats):
        self.name = name
        self.stats = stats
        self.revenue = revenue
        self.cost_living = cost_living
        self.population = population
        self.happiness = happiness
        self.tax = tax
        self.weariness = weariness
        self.tolerance = tolerance
    def pop_revenue(self):
        total_cost_living = self.population * self.cost_living
        total_revenue = total_cost_living - self.cost_living * (self.happiness * 15) * (self.population / 100)
    def pop_weariness(self):
        # Increase weariness every turn if tax is above 0.5
            if self.tax > 0.5:
                if self.name == "Farmers":
                    self.weariness = self.weariness + 2
                    print(f"{self.name} weariness increased to {self.weariness}")
                    if self.weariness >= self.tolerance:
                        print(f"{self.name} are revolting❌")
                        self.stats.playermoney = self.stats.playermoney - self.revenue * (self.population * 0.7)
            if self.tax > 0.6:
                if self.name == "Factory Workers":
                    print(f"{self.name} weariness increased to {self.weariness}")
                    self.weariness = self.weariness + 3
                    if self.weariness >= self.tolerance:
                        print(f"{self.name} are revolting❌")
                        self.stats.playermoney = self.stats.playermoney - self.revenue * (self.population * 0.7)
            if self.tax > 0.6:
                if self.name == "Engineers":
                    self.weariness = self.weariness + 5
                    print(f"{self.name} weariness increased to {self.weariness}")
                    if self.weariness >= self.tolerance:
                        print(f"{self.name} are revolting❌")
                        self.stats.playermoney = self.stats.playermoney - self.revenue * (self.population * 0.7)
            if self.tax > 0.6:
                if self.name == "Scientist":
                    print(f"{self.name} weariness increased to {self.weariness}")
                    self.weariness = self.weariness + 7
                    if self.weariness >= self.tolerance:
                        print(f"{self.name} are revolting❌")
                        self.stats.playermoney = self.stats.playermoney - self.revenue * (self.population * 0.7)    
                
            if self.tax > 0.7:
                if self.name == "Politicians":
                    self.weariness = self.weariness + 10
                    print(f"{self.name} weariness increased to {self.weariness}")
                    if self.weariness >= self.tolerance:
                        print(f"{self.name} are revolting❌")
                        self.stats.playermoney = self.stats.playermoney - self.revenue * (self.population * 0.7)
            if self.tax > 0.3:
                if self.name == "Elites":
                    self.weariness= self.weariness + 10
                    print(f"{self.name} weariness increased to {self.weariness}")
                    if self.weariness >= self.tolerance:
                        print(f"{self.name} are revolting❌")
                        self.stats.playermoney = self.stats.playermoney - self.revenue * (self.population * 0.7)
        # Decrease weariness every turn if tax is below 0.
        
    
turn = 1
#Running Script
def start_menu():
    try:
        print("Welcome to Economic Empires!💸")
        print("-" * 30)
        time.sleep(1)
        print("Please select your gamemode!🎮")
        time.sleep(1)
        print("1. Economic Domination💵 \n2. Militarily Domination🪖\n3. Free Mode🏆\n4. Quit❌")
        selected_gamemode = input("Select your gamemode by entering the number: ")
        
        if selected_gamemode == "1":
            print("You have selected Economic Domination")
            print("Information:\n Economic Domination requires your nation to dominate the world trade value by encompassing 90% of all traded items📦")
            time.sleep(0.5)
            confirmation_gamemode = input("Do you confirm to play this gamemode🤔 Y/N: ").lower()

            if confirmation_gamemode == "y":
                print("Your game is now starting!")
                time.sleep(1)
                print("Now it's time for you to select your country.")
                time.sleep(0.5)

                countries_lookup = input("Would you like to see the major or minor countries? 1/2 or N to skip: ")
                if countries_lookup == "1":
                    print("Major countries:", major_countries)
                    show_minor = input("Would you like to see the minor countries? Y/N: ").lower()
                    if show_minor == "y":
                        print("Minor countries:", minor_countries)
                    selected_country = input("Please select a country: ")

                elif countries_lookup == "2":
                    print("Minor countries:", minor_countries)
                    show_major = input("Would you like to see the major countries? Y/N: ").lower()
                    if show_major == "y":
                        print("Major countries:", major_countries)
                    selected_country = input("Please select a country: ")
                elif countries_lookup == "N":
                    selected_country = input("Please select a country: ")
                else:
                    print("Invalid choice. Restarting...")
                    return start_menu()

                if selected_country.capitalize() in major_countries or selected_country.capitalize() in minor_countries:
                    print("Success! You selected:", selected_country)
                    print(f"Welcome to the command of {selected_country}")
                    return selected_country
                else:
                    print("This country is not available.")
                    return start_menu()

            elif confirmation_gamemode == "n":
                return start_menu()

        elif selected_gamemode == "4":
            print("You have quit the game.")
            sys.exit()

        else:
            print("Invalid option selected. Restarting menu.")
            return start_menu()

    except Exception as e:
        print("Something went wrong:", e)
        return None
player = PlayerStats()
#POPS---------------------------------------------------
farmers = Population("Farmers", 3, 1, 25000, 80, 0.05, 0, 90, player)
factory_workers = Population("Factory Workers", 5, 3, 10000, 0.02, 65, 0, 70, player)
engineers = Population("Engineers", 10, 6, 2500, 90, 0.025, 0, 50, player)
scientist = Population("Scientist", 15, 8, 1000, 95, 0.3, 0, 40, player)
politicians = Population("Politicians", 25, 10, 250, 98, 0.5, 0, 20, player)
elites = Population("Elites", 150, 50, 50, 99, 0.10, 0, 10, player)
#Buildings-----------------------------------------------
farm = Buildings("Farm", 1500, player)
factory = Buildings("Factory", 2500, player)
highway = Buildings("Highway", 1200, player)
infrastructure = Buildings("Infrastructure", 3000, player)
#Buildings-----------------------------------------------
#Clothing Resources--------------------------------------
cotton = Resources("Cotton", 122, "Raw", player)
wool = Resources("Wool", 244, "Raw", player)
leather = Resources("Leather", 330, "Raw", player)
silk = Resources("Silk", 400, "Raw", player)
#--------------------------------------------------------
#Manufactured Resources
clothing = Resources("Clothing", 600, "Manu", player)
luxury_clothing = Resources("Luxury Clothing",900, "Manu", player)

#Run the Economic Domination gamemode
def calculate_population_growth(stats: PlayerStats):
    stats.playerpop_growth = stats.base_pop_growth * stats.food_investment_multiplier
def Economic_domination_game_run(selected_country, player_stats):
    global player_resources, turn 
    player.Viewstats()    # Apply earnings at the start of the turn
    calculate_population_growth(player_stats)
    for r in player_resources:
        r.apply_turn_earnings()
    for pop in [farmers, factory_workers, engineers, scientist, politicians, elites]:
        pop.pop_weariness()

    time.sleep(1)
    print(f"Turn: {turn}🏁")
    print("Your options to command are:\n 1. Select Buildings🏢\n 2. Invest into infrastructure🏗️\n 3. Manage Resource Production🛢️\n 4. Create/End trade route📦\n 5. Economics management💵 \n 6. View Game Stats📈 \n 7. Skip Turn❌")
    selected_action = input("What is your action:")
    if selected_action == "1":
        print("Building options are:\n1. Farm🌾 - increase population growth\n2. Factory🏭 - increase manufactory production\n3. Highway🛣️ - increased trade efficiency")
        building_action = input("What is your choice:")
        if building_action == "1":
            farm.build_farm()
            Economic_domination_game_run(selected_country, player_stats)
            
        if building_action == "2":
            factory.build_factory()
            Economic_domination_game_run(selected_country, player_stats)
            
        if building_action == "3":
            highway.build_highway()
            Economic_domination_game_run(selected_country, player_stats)
            
    elif selected_action == "2":
        print(f"You are now managing {selected_country} infrastructure🏗️")
        print("1. Increase build limit⬆️")
        infrastructure_action = input("What is your choice:")
        if infrastructure_action == "1":
            infrastructure.build_infrastructure()
            Economic_domination_game_run(selected_country, player_stats)
            
            
    elif selected_action == "3":
        print(f"You are now managing {selected_country} resources🛢️")
        resource_type_selected = input("What resource type would you like to manage (Raw 1.) or (Manufactored 2.)🌾👔:")
        if resource_type_selected == "1":
            raw_resource_names = [wool, leather, silk, cotton]
            for r in raw_resource_names:
                r.raw_resourcetype()
            selected_raw_resource = input("Which Raw resource would you like to manange❓:").capitalize()
        #loops through to make sure that the resource does exist\
            if selected_raw_resource in [r.name for r in raw_resource_names]:
                for r in raw_resource_names:
                    if r.name == selected_raw_resource:
                        print(r.manage_production())
                        if r not in player_resources:
                            player_resources.append(r)
                        break
        if resource_type_selected == "2":
                manu_resource_names = [clothing, luxury_clothing]
                for r in manu_resource_names:
                    r.manu_resourcetype()
                selected_manu_resource = input("Which manufactured resource would you like to manage❓:").capitalize()
                if selected_manu_resource in [r.name for r in manu_resource_names]:
                    for r in manu_resource_names:
                        if r.name == selected_manu_resource:
                            r.manage_production()
                        if r not in player_resources:
                            player_resources.append(r)
                        break
        else:
            print("That resource does not exist❌")

            Economic_domination_game_run(selected_country, player_stats)
    elif selected_action == "5":
        print("You are now managing your economy💵")
        print("1. Tax Rates📊\n2. Economic Investments💵\n3. Policies \n4. Population Information👯")
        economic_action = input("What is your choice🤔:")
        if economic_action == "1":
            print("You are now managing your tax rates📊")
            print(" 1. Farmers🌾\n 2. Factory Workers🏭\n 3. Engineers🛠️\n 4. Scientist🔬\n 5. Politicians🏛️\n 6. Elites💎")
            pop_tax_selected = input("What population would you like to manage the tax rates of👨‍👩‍👧‍👦:")
            if pop_tax_selected == "1":
                print(f"The current tax rates of Farmers🌾 is {farmers.tax}")
                new_tax_rate = float(input(f"What would you like the new {farmers.name} tax rate to be❓:"))
                if new_tax_rate > 1:
                    print("Tax rate cannot be above 1❌")
                else:
                    farmers.tax = new_tax_rate
                    print("Farmers tax rate updated successfully✅")
            elif pop_tax_selected == "2":
                print(f"The current tax rates of Factory Workers🏭 is {factory_workers.tax}")
                new_tax_rate = float(input(f"What would you like the new {factory_workers.name} tax rate to be❓:"))
                if new_tax_rate > 1:
                    print("Tax rate cannot be above 1❌")
                else:
                    factory_workers.tax = new_tax_rate 
                    print("Factory Workers tax rate updated successfully✅")
            elif pop_tax_selected == "3":
                print(f"The current tax rates of Engineers🛠️ is {engineers.tax}")
                new_tax_rate = float(input(f"What would you like the new {engineers.name} tax rate to be❓:"))
                if new_tax_rate > 1:
                    print("Tax rate cannot be above 1❌")
                else:
                    engineers.tax = new_tax_rate 
                    print("Engineers tax rate updated successfully✅")
            elif pop_tax_selected == "4":
                print(f"The current tax rates of Scientist🔬 is {scientist.tax}")
                new_tax_rate = float(input(f"What would you like the new {scientist.name} tax rate to be❓:"))
                if new_tax_rate > 1:
                    print("Tax rate cannot be above 1❌")
                else:
                    scientist.tax = new_tax_rate 
                    print("Scientist tax rate updated successfully✅")
            elif pop_tax_selected == "5":
                print(f"The current tax rates of Politicians🏛️ is {politicians.tax}")
                new_tax_rate = float(input(f"What would you like the new {politicians.name} tax rate to be❓:"))
                if new_tax_rate > 1:
                    print("Tax rate cannot be above 1❌")
                else:
                    politicians.tax = new_tax_rate 
                    print("Politicians tax rate updated successfully✅")
            elif pop_tax_selected == "6":
                print(f"The current tax rates of Elites💎 is {elites.tax}")
                new_tax_rate = float(input(f"What would you like the new {elites.name} tax rate to be❓:"))
                if new_tax_rate > 1:
                    print("Tax rate cannot be above 1❌")
                else:
                    elites.tax = new_tax_rate 
                    print("Elites tax rate updated successfully✅")
            else:
                print("That population does not exist❌")


        if economic_action == "2":
            print("Economic Investments")
            print("1. Industry🏭")
            print("2. Food🍉")
            economic_decision = input("What Economic Sphere do you want to invest in?")
            if economic_decision == "1":  # Industry
                print("You are now investing into Industry:")
                try:
                    industry_investment_amount = float(input("How much money💵 would you like to invest into Industry? "))
                    if industry_investment_amount > player_stats.playermoney:
                        print("Not enough money❌")
                    else:
                        player_stats.playermoney -= industry_investment_amount
                        # Each $10 invested increases earnings by 1x
                        player_stats.industry_investment_multiplier += industry_investment_amount / 10
                        print(f"Industry investment successful! Resource earnings are now multiplied by {player_stats.industry_investment_multiplier:.2f}✅")
                except ValueError:
                    print("Invalid input❌")
            elif economic_decision == "2": #food
                food_investment_amount = float(input("How much money💵 would you like to invest into the food Industry🍉?"))
                print("You are now investing into the food industry")
                if food_investment_amount > player_stats.playermoney:
                    print("Not enough money❌")
                elif food_investment_amount <= player_stats.playermoney:

                        player_stats.playermoney -= food_investment_amount
                        player_stats.food_investment_multiplier = player_stats.food_investment_multiplier + food_investment_amount / 100
                        player_stats.playerpop_growth = player_stats.playerpop_growth * player_stats.food_investment_multiplier
                        print(f"Industry investment successful! Population growth are now multiplied by {player_stats.food_investment_multiplier:.2f}✅")



        if economic_action == "4":
            print("Population Information👯:")
            print(f"Farmers🌾: Population: {farmers.population}, Happiness: {farmers.happiness}, Tax Rate: {farmers.tax}, Weariness: {farmers.weariness}")
            print(f"Factory Workers🏭: Population: {factory_workers.population}, Happiness: {factory_workers.happiness}, Tax Rate: {factory_workers.tax}, Weariness: {factory_workers.weariness}")
            print(f"Engineers🛠️: Population: {engineers.population}, Happiness: {engineers.happiness}, Tax Rate: {engineers.tax}, Weariness: {engineers.weariness}")
            print(f"Scientist🔬: Population: {scientist.population}, Happiness: {scientist.happiness}, Tax Rate: {scientist.tax}, Weariness: {scientist.weariness}")
            print(f"Politicians🏛️: Population: {politicians.population}, Happiness: {politicians.happiness}, Tax Rate: {politicians.tax}, Weariness: {politicians.weariness}")
            print(f"Elites💎: Population: {elites.population}, Happiness: {elites.happiness}, Tax Rate: {elites.tax}, Weariness: {elites.weariness}")
    
    
    
    elif selected_action== "7":
        turn = turn + 1
        Economic_domination_game_run(selected_country, player_stats)
    Economic_domination_game_run(selected_country, player_stats)
selected_country = start_menu()
# Main game loop (replace recursive calls)
selected_country = start_menu()
player_stats = PlayerStats()

turn = 1
while True:
    Economic_domination_game_run(selected_country, player)
    turn += 1
    
#----------------------------
#TBH
'''

class countries:
    def __init__(self, name):
        self.name = name
    def get_information(self):
        print(f"The country is {self.name}")
class major(countries):
    starting_money = 25000
class minor(countries):
    starting_money = 15000
    pass
'''