import json
print("Librería cargada")
with open("/home/devasc/labs/devnet-src/parsing/myfile.json", "r") as json_file:
    ourjson = json.load(json_file)
print("Token:", ourjson["access_token"])
print("Tiempo antes que expire:", ourjson["expires_in"], "segundos")
