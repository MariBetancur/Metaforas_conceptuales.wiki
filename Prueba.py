import json

# Load data from the two JSON files
with open("D:\My Docs\Downloads\Datos Metaforas\Metaforas.json", "r") as file:
    metaforas_data = json.load(file)

with open("D:\My Docs\Downloads\Datos Metaforas\Dominios.json", "r") as file:
    dominios_data = json.load(file)

# Extract the relevant information
metaforas = metaforas_data.get("InfoMetaforas", [])
dominios = dominios_data.get("InfoDominios", [])

# Perform a join operation
result = []
for metafora in metaforas:
    metafora_info = {
        "Metaforas": metafora.get("Metaforas", ""),
        "Expresion linguistica": metafora.get("Expresion linguistica", ""),
        "Origen": metafora.get("Origen", ""),
        "Dominio fuente": metafora.get("Dominio fuente", ""),
        "Dominio meta": metafora.get("Dominio meta", ""),
        "linkeable": metafora.get("linkeable", "")
    }

    for dominio in dominios:
        como_dominio_fuente = dominio.get("Como dominio fuente", [])[0]
        if como_dominio_fuente and como_dominio_fuente.get("1") == metafora_info["Metaforas"]:
            dominio_info = {
                "Dominios": dominio.get("Dominios", ""),
                "Dominios relacionados": dominio.get("Dominios relacionados", []),
                "linkeable": dominio.get("linkeable", "")
            }
            result.append({**metafora_info, **dominio_info})

# Convert the result to a JSON-formatted string
result_json = json.dumps(result, indent=4)

# Print or use the JSON-formatted string
print(result_json)