import sounddevice as sd

print("=== Peripheriques audio detectes ===\n")
print(sd.query_devices())
print("\n=== Peripherique d'ENTREE par defaut ===")
print(sd.query_devices(kind="input"))