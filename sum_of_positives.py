def sum_of_positives(my_list: list):
  sum = 0 # Intialize variable to hold the value of the sums
  index = 0 # Initialize index helper
  for item in my_list: # Loop to iterate through the list
    if my_list[index] > 0: # Add only positive valuse to the sum variable
      sum += my_list[index] 
    index += 1  # Move index forward
  return sum
    

if __name__ == "__main__":
    my_list = [1, -2, 3, -4, 5]
    print(sum_of_positives(my_list))
