data = {
"användare": [
("alice", {"ålder": 25, "roller": ("analyst", "vpn"), "aktiv": True}),
("bob", {"ålder": 22, "roller": ("webadmin",), "aktiv": False}),
("charlie", {"ålder": 23, "roller": ("analyst", "sql"), "aktiv": True}),
("diana", {"ålder": 24, "roller": ("vpn",), "aktiv": False}),
("eve", {"ålder": 21, "roller": ("analyst", "vpn", "sql"), "aktiv": True}),
],
"system": {
"analyst": {"användare": {"alice", "charlie", "eve"}},
"vpn": {"användare": {"alice", "diana", "eve"}},
"sql": {"användare": {"bob", "charlie", "eve"}},
}
}
for user in data["användare"]:
        if user[1]["aktiv"]:
                print (user[0])
aktiva_anvandare = []
for user in data ["användare"]:
        if user[1]["aktiv"]:
                aktiva_anvandare.append(user[0])
                
print (aktiva_anvandare)

unika_roller = set()
for user in data["användare"]:
        if user[1]["aktiv"]:
                for roll in user[1]["roller"]:
                        unika_roller.add(roll)
print (unika_roller)