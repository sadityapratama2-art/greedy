#knapsack
def fractional_knapsack(value,weight,capacity):
    index = list(range(len(value)))
    ratio = [v/w for v, w in zip(value, weight)]
    index.sort(key=lambda i: ratio[i], reverse=True)

    max_value = 0
    fractions = [0]*len(value)
    for i in index:
        if weight[i] <= capacity:
            fractions[i] = 1
            max_value += value[i]
            capacity -+ weight[i]
        else:
            fractions[i] = capacity/weight[i]
            max_value += value[i]*capacity/weight[i]
            break
    return max_value,fractions

n = int(input('enter number on items: '))
value = input('enter the values of the {} item(s) in order: '.format(n)).split()
value = [int(v) for v in value]
weight = input('enter the positive weigth of the {} item(s) in order: '.format(n)).split()
weight = [int(w) for w in weight]
capacity = int(input('enter maximum weight: '))

max_value, fractions = fractional_knapsack(value, weight, capacity)
print('the maximum value of the items that can be carried: ', max_value)
print('the franctions in which the items should be taken: ', fractions)