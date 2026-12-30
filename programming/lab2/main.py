companies = {
    "Alpha": 50000,
    "Beta": 65000,
    "Gamma": 72000,
    "Delta": 48000,
    "Omega": 81000,
    "Sigma": 55000,
    "Lambda": 60000
}

keys_list = list(companies.keys())
print(keys_list)

for key, value in companies.items():
    print(f"{key}: {value}")

query = input("Company: ")
if query in companies:
    print("Found")
else:
    print("Not found")

reversed_dict = {}
for key, value in companies.items():
    reversed_dict.setdefault(value, []).append(key)

print(reversed_dict)