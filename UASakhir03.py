data = [12, 45, 5, 67, 32, 66, 78, 10, 17, 9]

print("Data sebelum diurutkan:", data)

n = len(data)
for i in range(n-1):
    for j in range(n-i-1):
        if data[j] < data[j+1]:  # tanda < supaya besar → kecil
            data[j], data[j+1] = data[j+1], data[j]

print("Data setelah diurutkan (descending):", data)
