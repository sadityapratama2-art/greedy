from operator import index


def SelectionSort(val):
    for i in range(len(val)-1,0,-1):
        Max=0
        for I in range(1,i+1):
            if val[i]>val[Max]:
                Max = I
            temp = val[i]
            val[i] = val[Max]
            val[Max] = temp

angka = [22,10,15,3,8,2]
SelectionSort(angka)
print(angka)

def BubbleSort(X):
    for i in range(len(X)-1,0,-1):
        Max=0
        for I in range(1,i+1):
            if X[I]>X[Max]:
                Max = I
        temp = X[i]
        X[i] = X[Max]
        X[Max] = temp

Hasil = [22,10,15,3,8,2]
BubbleSort(Hasil)
print(Hasil)


def InsertSort(val):
    for i in range(1,len(val)):
        a = val[i]
        b = i
        while b>0 and val[b-1]>a:
            val[b]=val[b-1]
            b = b-1
        val[b]=a

angka = [22,10,15,3,8,2]
InsertSort(angka)
print(angka)