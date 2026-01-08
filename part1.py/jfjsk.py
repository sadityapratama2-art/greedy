# program matriks 3x3 (penjumlahan dan pengurangan)

print("Input matriks A (3x3)")
A = []
for i in range(3):
    baris = []
    for j in range(3):
        x = int(input(f"A[{i}][{j}]: "))
        baris.append(x)
    A.append(baris)

print("Input matriks B (3x3)")
B = []
for i in range(3):
    baris = []
    for j in range(3):
        x = int(input(f"B[{i}][{j}]: "))
        baris.append(x)
    B.append(baris)

# penjumlahan
C = []
for i in range(3):
    baris = []
    for j in range(3):
        baris.append(A[i][j] + B[i][j])
    C.append(baris)

# pengurangan
D = []
for i in range(3):
    baris = []
    for j in range(3):
        baris.append(A[i][j] - B[i][j])
    D.append(baris)

print("Hasil Penjumlahan:")
for i in C:
    print(i)

print("Hasil Pengurangan:")
for i in D:
    print(i)
