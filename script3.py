try:
    acl = int(input("Introduzca el número de ACL IPv4: "))
    
    if 1 <= acl <= 99 or 1300 <= acl <= 1999:
        print(f"La ACL {acl} es una ACL Estándar.")
    elif 100 <= acl <= 199 or 2000 <= acl <= 2699:
        print(f"La ACL {acl} es una ACL Extendida.")
    else:
        print("El número no corresponde a una lista de acceso (ACL) estándar o extendida.")
except ValueError:
    print("Por favor, introduzca un número entero válido.")
