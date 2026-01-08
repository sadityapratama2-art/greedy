import platform
import psutil

sisop = platform.system()
rilis = platform.release()
arsitektur = platform.architecture()
prosesor = platform.processor()
mesin = platform.machine()

ram = psutil.virtual_memory()
disk = psutil.disk_usage('/')

total_ram_gb = round(ram.total / (1024**3), 2)
total_disk_gb = round(disk.total / (1024**3), 2)

print(f"Sistem Operasi: {sisop} {rilis}")
print(f"Arsitektur: {arsitektur}")
print(f"Prosesor: {prosesor}")
print(f"Mesin: {mesin}")
print()

print(f"RAM: {ram.total}")
print(f"RAM dalam GB: {total_ram_gb} GB")
print()

print(f"Disk: {disk.total}")
print(f"Disk dalam GB: {total_disk_gb:.2f} GB")

# prniti urrefjfkj
