def margeSort(X):
    print("Bilangan Diurutkan ",X)
   
    if len(X) > 1:
        mid = len(X) // 2
        lefthalf = X[:mid]
        righthalf = X[mid:]
        
        margeSort(lefthalf)
        margeSort(righthalf)
        
        i = j = k = 0
        
        while i < len(lefthalf) and j < len(righthalf):
            if lefthalf[i] < righthalf[j]:
                X[k]=lefthalf[i]
                i=i+1
            else:
                X[k]=righthalf[j]
                j=j+1
            K=k+1

        while i < len(lefthalf):
                 X[k]=lefthalf[i]
                 i=i+1
                 k=k+1
        while j < len (righthalf):
             X[k]=righthalf[j]
             j=j+1
             k=k+1
             X = [22,10,15,3,8,2]
             margeSort(X)
             print("Merging ",X)

def quickSort(A):
    if len(A) <= 1:
        return A
    
    pivot = A[len(A) // 2]   # pilih pivot di tengah
    
    kiri = [x for x in A if x < pivot]
    tengah = [x for x in A if x == pivot]
    kanan = [x for x in A if x > pivot]
    
    return quickSort(kiri) + tengah + quickSort(kanan)

data = [22, 10, 15, 3, 8, 2]
hasil = quickSort(data)
print("Hasil Quick Sort:", hasil)
