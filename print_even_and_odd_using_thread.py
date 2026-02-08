# program for printing even and odd numbers asynchronously using threads

import threading
import time

def print_even(count):
	print("Even numbers are: ")
	for counter in range(1, count + 1):
		print(2 * counter)
def print_odd(count):
	print("Odd numbers are: ")
	for counter in range(1, count + 1):
		print(2 * counter + 1)

count = int(input("Enter how many even and odd numbers you want to print: "))
start_time = time.perf_counter()
thread_1 = threading.Thread(target = print_even, args = (count, ))
thread_2 = threading.Thread(target = print_odd, args = (count, ))
thread_1.start()
thread_2.start()
thread_1.join()
thread_2.join()
end_time = time.perf_counter()

print("Execution time: ", end_time - start_time)