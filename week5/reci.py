import csv
import csv
from datetime import datetime

def main():
    try:
        # Charger le catalogue
        products_dict = read_dictionary("products.csv", 0)

        # Variables pour les calculs
        total_items = 0
        subtotal = 0

        # Ouvrir la commande client
        with open("request.csv", "r") as request_file:
            reader = csv.reader(request_file)
            next(reader)  # sauter l’en-tête

            print("Inkom Emporium")  # nom du magasin

            for row in reader:
                product_id = row[0]
                quantity = int(row[1])

                # Chercher le produit dans le dictionnaire
                product_info = products_dict[product_id]
                name = product_info[1]
                price = float(product_info[2])

                # Calculs
                line_total = price * quantity
                subtotal += line_total
                total_items += quantity

                # Affichage
                print(f"{name}: {quantity} @ {price:.2f}")

        # Calcul taxe et total
        sales_tax = subtotal * 0.06
        total = subtotal + sales_tax

        # Résumé
        print(f"Number of Items: {total_items}")
        print(f"Subtotal: {subtotal:.2f}")
        print(f"Sales Tax: {sales_tax:.2f}")
        print(f"Total: {total:.2f}")
        print("Thank you for shopping at the Inkom Emporium.")
        print(datetime.now().strftime("%a %b %d %H:%M:%S %Y"))

    except FileNotFoundError as e:
        print(f"Error: missing file {e}")
    except KeyError as e:
        print(f"Error: unknown product ID {e}")
    except PermissionError as e:
        print(f"Error: permission denied {e}")


def read_dictionary(filename, key_column_index):
    """Read the contents of a CSV file into a compound dictionary
    and return the dictionary.

    Parameters:
        filename (str): le nom du fichier CSV à lire
        key_column_index (int): l’indice de la colonne qui servira de clé

    Returns:
        dict: dictionnaire dont les clés proviennent de la colonne choisie
              et les valeurs sont les lignes complètes du fichier
    """
    dictionary = {}
    try:
        with open(filename, mode="r", newline="") as csvfile:
            reader = csv.reader(csvfile)
            next(reader)  # sauter l’en-tête si le fichier en contient un
            for row in reader:
                key = row[key_column_index]
                dictionary[key] = row
    except FileNotFoundError as e:
        print(f"Erreur : fichier introuvable {e}")
    except PermissionError as e:
        print(f"Erreur : permission refusée {e}")
    return dictionary
