search_list= list(map(int,input("Enter the list of numbers separated by spaces: ").split()))
target=int(input("Enter the number to search for: "))
for i in range(len(search_list)):
    if search_list[i]==target:
        print(f"Number found at index {i}")
        break
else:
    print("Number not found in the list.")