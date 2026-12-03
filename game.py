import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split





VARIABLES = ["weight", "horsepower", "cylinders"]
TARGET = "conso_l100km"





def train_ai(path="cars.csv"):

    #LIRE ET CONVERTIRE LE FICHIER CSV
    cars = pd.read_csv(path) #lire et recuperer le fichier csv
    cars = cars[~cars["horsepower_imputed"].astype(bool)] #enlever les true de la liste
    cars_fr = pd.DataFrame({
        "name": cars["car_name"],
        "year": cars["model_year"],
        "weight": (cars["weight"] * 0.453592).round().astype(int),
        "horsepower": cars["horsepower"].astype(int),
        "cylinders": (cars["displacement"] * 16.3871).round().astype(int),
        "conso_l100km": (235.215 / cars["mpg"]).round(1)
    })
    cars = cars_fr.reset_index(drop=True)#refait la numerotation des lignes pour avoir 392vtr


    #Couper les données en entraînement et test
    X=cars[VARIABLES]
    y=cars[TARGET]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42)
    


    modele= LinearRegression()
    modele.fit(X_train, y_train)

    test = cars.loc[X_test.index]
    return modele, test






def read_propositions(text):
    text=text.replace(",", ".")
    try:
        val=float(text)
        if val<=0:
            return None
        else :
            return val
    except ValueError:
        return None








def compare(proposition_player, proposition_ai, real_value):

    ecart_player = abs(proposition_player - real_value)
    ecart_ai = abs(proposition_ai - real_value)

    if ecart_player < ecart_ai:
        return "player"
    elif ecart_player > ecart_ai:
        return "ai"
    else:
        return "draw"












def play_game(modele, test, nb_rounds=5):

    cars = test.sample(nb_rounds)
    score_player = 0
    score_ai = 0

    errors_player = []
    errors_ai = []

    for _, car in cars.iterrows():
        car_name = car["name"]
        car_year = car["year"]
        car_weight = car["weight"]
        car_horsepower = car["horsepower"]
        car_cylinders = car["cylinders"]
        car_conso = car[TARGET] 

        print(f"\n{car_name} ({car_year}) - Weight: {car_weight} kg, Horsepower: {car_horsepower} hp, Cylinders: {car_cylinders}cm³")


        proposition_player = None

        while proposition_player is None:
            proposition_player = read_propositions(input("Entrez votre estimation de la consommation (L/100km): "))

        proposition_ai = modele.predict(pd.DataFrame([car[VARIABLES]]))[0]
        

        result = compare(proposition_player, proposition_ai, car_conso)
        errors_player.append(abs(proposition_player - car_conso))
        errors_ai.append(abs(proposition_ai - car_conso))

        if result == "player":
            score_player += 1
            print(f"\nVous avez gagné ce round ! Votre estimation: {proposition_player}, Estimation AI: {proposition_ai}, Consommation réelle: {car_conso}")
            print(f"Votre score: {score_player}, Score AI: {score_ai}")


        elif result == "ai":
            score_ai += 1
            print(f"\nL'IA a gagné ce round ! Votre estimation: {proposition_player}, Estimation AI: {proposition_ai}, Consommation réelle: {car_conso}")
            print(f"Votre score: {score_player}, Score AI: {score_ai}")


        elif result == "draw":
            print(f"\nÉgalité ! Votre estimation: {proposition_player}, Estimation AI: {proposition_ai}, Consommation réelle: {car_conso}")
            print(f"Votre score: {score_player}, Score AI: {score_ai}")
        else:
            print("Erreur dans la comparaison des résultats.") 

    print(f"\nErreur moyenne du joueur: {sum(errors_player)/len(errors_player)}")
    print(f"Erreur moyenne de l'IA: {sum(errors_ai)/len(errors_ai)}")



if __name__ == "__main__":
    modele, test = train_ai()
    play_game(modele, test)

        

        