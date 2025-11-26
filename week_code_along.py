import random
words=["big", "more",'change']
def main():
    numbers=[16.2,75.1,52.3]
    
    words_list=[]
    print(numbers)
    append_random_number(numbers,)
    print(numbers)
    append_random_number(numbers,3)
    print(numbers)
    
    
    append_random_words(words_list)
    print(words_list)
    append_random_words(words_list,4)
    print(words_list)
def append_random_words(w_list,quantity=1):
    for _ in range(quantity):
        w_list.append(random.choice(words))

def append_random_number(numlist, quantity=1):
    for _  in range(quantity):
         num=random.uniform(0,100)
         num=round(num,1)
         numlist.append(num)

if __name__ == "__main__":
    main()