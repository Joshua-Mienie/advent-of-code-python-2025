"""Advent of Code 2025 - Day 1"""
def read_data(file_path):
    try:
        with open(file_path) as file:
            content = file.readlines()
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
    print("The dial starts by pointing at 50")

    for i in data:
        print("starting head: " + str(head) + "\nThe dial is rotated " + i + " to point at :" )
        val_ext = int(i.strip('LR\n'))
        if 'L' in i:


            times = ( val_ext + (99 - head )) // 100
            print("times: " + str(times))
            for _ in range(times):
                print("during this rotation, it points at 0 once.")
                count += 1
            head = (head - val_ext) % 100

        if 'R' in i:

            times = (head + val_ext) // 100
            for _ in range(times):
                print("during this rotation, it points at 0 once.")
                count += 1
            head = (head + val_ext) % 100

        print("head: " + str(head) + "\n")



    print("\nFinal Results:")
    print("count: " + str(count))
    print("head: " + str(head))


file_path = '2025/data/inputs/01.txt'
data = read_data(file_path)
# print(data)
# problem1(data)
problem2(data)

# correct answer is 999 for question 1
# question 2 is 2028 is too low
# question 2 6479 is too high
#5070 is incorrect
#5314 is incorrect
#4606 is incorrect
#5601 is incorrect
# question 2 answer is 6099