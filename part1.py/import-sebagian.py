from platform import system, release, architecture, processor, machine
from psutil import virtual_memory
import sys

try:
    sisop = system()
    rilis = release()
    arsitektur = architecture()
    prosesor = processor()
    mesin = machine()
    ram = virtual_memory()
    #disk = disk_usage('/')

except:
    print("ada pesan eror:", sys.exc_info()[1])
total_ram_gb = round(ram.total / (1024*3),2)
free_ram_gb = round(ram.free / (1024**3),2)
used_ram_gb = round(ram.used / (1024**3),2)

print(f"Sistem Operesi: {sisop} {rilis}")
print(f"RAM Free: {free_ram_gb}")
print(f"RAM Total: {total_ram_gb}")
print(f"RAM Used: {used_ram_gb}")