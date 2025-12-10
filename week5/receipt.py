import csv
from datetime import datetime 


def main ():
    try:
        products_dict = read_dictionary ("products.csv", 0)
        total_items =0
        subtotal= 0

        with open("request.csv", "rt") as request_file:
            reader=csv.reader(request_file)
            next(reader)
            for row in reader :
                product_id=row[0]
                quantity = int(row[1])
                
                product_property=products_dict[product_id]
                name=product_property[1]
                price= float(product_property[2])

                line_total=price *quantity 
                subtotal += line_total
                total_items += quantity
                print(f"{name}: {quantity} @ {price:.2f}")
        
        sales_tax = subtotal * 0.06
        total =subtotal + sales_tax

        print(f"Number of Items: {total_items}")
        print(f"Subtotal: {subtotal:.2f}")
        print(f"Sales Tax: {sales_tax:.2f}")
        print(f"Total: {total:.2f}")
        print("Thank you to choice us, Super Market SELACE and you make a winning team.")
        print(datetime.now().strftime("%a %b %d %H:%M:%S %Y"))

    except FileNotFoundError as e:
        print(f"Error: file not found {e}")
    except KeyError as e:
        print(f"Error: This ID does not correspond to any item {e}")
    except PermissionError as e:
        print(f"Error: permission denied {e}")



def read_dictionary( filename , key_column_index):
    dictionary={}
    try :

        with open(filename, "rt") as csvfile :
            csvreader=csv.reader(csvfile)
            next(csvreader)
            for row in csvreader:
                key= row [key_column_index]
                dictionary[key]= row
    except FileNotFoundError as e:
        print(f"Error : file not found {e}")
    except PermissionError as e:
        print(f"Error: permission denied {e}")

    return dictionary

if __name__ == "__main__":
    main()