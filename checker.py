password = input("Gib ein Passwort ein: ")
leange = len(password)
print(f"Dein Passwort hat {leange} Zeichen.")

if leange < 8:
    print("Schwach")
elif leange < 12:
    print("Mittel")
else:
    print("Stark")
