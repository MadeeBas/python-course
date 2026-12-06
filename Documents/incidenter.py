

incidenter = []
while True: 
     print("\n ---INCIDENT MANAGEMANT ---")
     print("1.Add incident")
     print("2.Delete incident")
     print ("3. Show incident")
     print ("4. Save incident")
     print("5.Exit")

     option = input("Choose an option: 1,2,3,4,5")
     # add incident
     if option == "1":
       print("You selected Add incident")

       ny_incident = input("Enter an incident")
       incidenter.append(ny_incident)

       print("Successfully entered new incident!")
       print(incidenter)

     elif option == "2":
      # delete incident
       print("You selected Delete incident")

       updated_incident = input("Which incident you want to delete?")

       if updated_incident in incidenter:
         incidenter.remove(updated_incident)
         print("Successfully deleted the incident!")
       else:
         print("Incident not found!")
       print (incidenter)

     # show incident
     elif option == "3":
       print ("You selected Show incident")
       if incidenter:
         print(incidenter)
       else: 
         print ("No incident available ")
      # save incident
     elif option == "4":
       print ("You selected Save the incident")
     
       filename = input("Where you want to save the file?")
     
       with open (filename, "w") as file:
         for incident in incidenter:
           file.write(incident + "\n")
         print("Incidents saved successfully!")
         
     elif option == "5":
       print("You selected Exit")
       break
     else: 
      print("invalid option! Please choose between 1 and 5.")


   

