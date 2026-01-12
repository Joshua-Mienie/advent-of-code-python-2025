"""Advent of Code 2025 - Day 1"""
def read_data(file_path):
    try:
        with open(file_path, 'r') as file:
            content = file.readlines() # Read the entire content as a list of strings
            return content
    except FileNotFoundError:
        print(f"Error: The file {file_path} was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

def problem1(data):
    count = 0
    head = 50
    print("The dial starts by pointing at 50")

    for i in data:
        if head == 0:
            count += 1
        if 'L' in i:
            head = head - int(i.strip('L\n'))%100
            while head < 0:
                head = 100 + head
      
        if 'R' in i:
            head = head + int(i.strip('R\n'))%100
            while head > 99:
                # head = -1 + (head%99)
                head = head - 100


        print("The dial is rotated " + i + " to point at " + str(head))


    print("count: " + str(count))
    print("head: " + str(head))

def problem2(data):
    count = 0
    head = 50
    prev_head = 50
    next_head = 50
    print("The dial starts by pointing at 50")

    for i in data:
        print("\nThe dial is rotated " + i + " to point at " + str(head))
        if head == 0:
            count += 1
            print("The dial is pointing at 0.")
        if 'L' in i:
            deductable = int(i.strip('L\n'))%100
            if deductable/100 >= 1 :
                print("during this rotation, it points at 0 once.")
                count += 1
            head = head - deductable
            while head < 0:
                if  head != 0:
                    print("during this rotation, it points at 0 once.")
                    count += 1
                head = 100 + head
                
      
        if 'R' in i:
            deductable = int(i.strip('R\n'))%100
            if deductable/100 >= 1:
                print("during this rotation, it points at 0 once.")
                count += 1
            head = head + deductable
            while head > 99:
                if  head != 0:
                    print("during this rotation, it points at 0 once.")
                    count += 1
                head = head - 100
                



        

    print("count: " + str(count))
    print("head: " + str(head))


file_path = '2025/data/examples/01.txt'
data = read_data(file_path)
# print(data)
# problem1(data)
problem2(data)

# correct answer is 999 for question 1
# question 2 is 2028 is too low
