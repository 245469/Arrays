###
# Bubble sort
#
def bubble_sort(arr):
    n = len(arr)

    for i in range(n):
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                # zamiana miejscami
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr

if __name__ == "__main__":

    car_fuel_consumption = [7.2, 6.8, 7.5, 7.0, 7.1, 6.9, 7.3]
    print("Car fuel consumption (before):", car_fuel_consumption)
    sorted_car_fuel_consumption = bubble_sort(car_fuel_consumption)
    print("Car fuel consumption (after): ", sorted_car_fuel_consumption)

    print()

    bank_transactions = [-150, -20, 300, -45, -60, 500, -120]
    print("Bank transactions (before):", bank_transactions)
    sorted_bank_transactions = bubble_sort(bank_transactions)
    print("Bank transactions (after): ", sorted_bank_transactions)