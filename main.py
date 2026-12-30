import pandas as pd
import numpy as np
import array as arr
import random
from datetime import datetime
today_date=datetime.now().date()
agent_pnr=random.randint(10000,19999)
customer_pnr=random.randint(10000,19999)
def agent_login():
    print("welcome to AGENT LOGIN PAGE...\n")
    agent_user=input("Enter the Username     :")
    agent_password=input("Enter the password : ")

    return agent_user,agent_password
    
def agent_ticket(today_date,agent_pnr,agent_selected_reservation,agent_distance,fare,agent_source,agent_destination):
    print("----------------THE RAILWAY---------------")
    print("------------------------------------------")
    print("Date         :",today_date)
    print("PNR NO       :",agent_pnr)
    print("Reservation  :",agent_selected_reservation)
    print("Fare         :",round(agent_distance*fare),"₹")
    print("Source       :",agent_source)
    print("Destination  :",agent_destination)
    print("-----------Thank You-----------------------")
     
def customer_ticket(today_date,customer_pnr,customer_selected_reservation,customer_distance,fare,customer_source,customer_destination):
    print("----------------THE RAILWAY---------------")
    print("------------------------------------------")
    print("Date         :",today_date)
    print("PNR NO       :",customer_pnr)
    print("Reservation  :",customer_selected_reservation)
    print("Fare         :",round(customer_distance*fare),"₹")
    print("Source       :",customer_source)
    print("Destination  :",customer_destination)
    print("-----------Thank You-----------------------")
     
def customer_login():
    print("Welcome to Customer login PAGE.....")
    user=input("Enter the Username of User :")
    password=input("Enter the password of User :")
    
    return user,password
    
#the Bellow file conists of only the stations list and no of kilometers and intermediate stations
df=pd.read_excel(r"/storage/emulated/0/Download/South_Central_Railway_With_Direct_Train_Names.xlsx")
df1=pd.read_excel(r"/storage/emulated/0/Download/South_Central_Railway_With_Direct_Train_Names (3).xlsx",sheet_name="Source_Destination")
df2=pd.read_excel(r"/storage/emulated/0/Download/South_Central_Railway_With_Direct_Train_Names (3).xlsx",sheet_name="Train_Examples")
df3=pd.read_excel(r"/storage/emulated/0/Download/South_Central_Railway_With_Direct_Train_Names (3).xlsx",sheet_name="Fare")
#print(df)

#file of agents
agent_df=pd.read_excel(r"/storage/emulated/0/Download/Agent_Details.xlsx")
#print(agent_df)
#File of customer 
customer_df=pd.read_excel(r"/storage/emulated/0/Download/Customer_Login_Details.xlsx")
# Function console of login page:
def console():
    print(" ---------------------------")
    print("|                           |")
    print("|     ---SOUTH CENTRAL--    |")
    print("|         --RAILWAY--       |")
    print("|                           |")
    print("|                           |")
    print("|ENTER 1 FOR AGENT LOGIN    |")
    print("|ENTER 2 FOR CUSTOMER LOGIN |")
    print("|ENTER 3 FOR REGISTRATION   |")
    print("|Enter 4 For SUPPORT        |")
    print(" ---------------------------")
    
console()
choice=int(input("Enter your selection: "))
match choice:

    case 1:
        agent_user,agent_password=agent_login()
        
        if ((agent_df["Username"]==agent_user) & (agent_df["Password"]==agent_password)).any():
            print("welcomeback!!!!")
            print("",agent_df.loc[(agent_df["Username"]==agent_user) & (agent_df["Password"]==agent_password),"Agent_Name"].values[0])
            
        else:
            print("Invalid credentials!!!")
            exit(0)
        print("\n---AGENT DASHBOARD--")
        while (1):
            print("1.TRAIN TICKET BOOKING\n2.TICKET MANAGEMENT\n3.PAYMENT AND BANK DETAILS\n4.TRAIN INFORMATION")
            agentchoice=int(input("\nENTER YOUR CHOICE: "))
            match agentchoice:
                case 1 | "TRAIN TICKET BOOKING":
                    print(df.Station_Name)
                    agent_source=input("Enter the source staion name(ex:-kacheguda )\n\n Enter your selection:")
                    agent_destination=input("Enter the destination station in number(ex:-kamareddy)\n\nEnter your selection:")
                    if ((df1["Source_Station"]==agent_source) & (df1["Destination_Station"]==agent_destination)).any():
                        agent_train=df1.loc[(df1["Source_Station"]==agent_source) & (df1["Destination_Station"]==agent_destination),"Train_Name"].values
                    for train in agent_train:
                        print(train)
                            
                    agent_selected_train=input("Enter the name of train : ")
                    if(df1["Train_Name"]==agent_selected_train).any():
                        agent_distance=df1.loc[(df1["Source_Station"]==agent_source) & (df1["Destination_Station"]==agent_destination) & (df1["Train_Name"]==agent_selected_train),"Approx_Distance_KM"].values[0]
                        print(df3.loc[df3["Train Name"]==agent_selected_train,"Reservation Class"])
                        agent_selected_reservation=input("\nEnter the Reservation to book :")
                    else:
                        print("You Entered a wrong train name!!!!")
                        exit(0)
                    if agent_selected_reservation in ["General","GN"]:
                        fare=0.35
                        agent_ticket(today_date,agent_pnr,agent_selected_reservation,agent_distance,fare,agent_source,agent_destination)
                        
                    elif agent_selected_reservation in ["Second Sitting","2S"]:
                        fare=0.35
                        agent_ticket(today_date,agent_pnr,agent_selected_reservation,agent_distance,fare,agent_source,agent_destination)
                        
                    elif agent_selected_reservation in ["Sleeper","SL"]:
                        fare=0.60
                        agent_ticket(today_date,agent_pnr,agent_selected_reservation,agent_distance,fare,agent_source,agent_destination)
                        
                    elif agent_selected_reservation in ["AC Chair Car","CC"]:
                       fare=1.22
                       agent_ticket(today_date,agent_pnr,agent_selected_reservation,agent_distance,fare,agent_source,agent_destination)
                        
                        
                    elif agent_selected_reservation in ["AC 3 Tier","3A"]:
                        fare=1.50
                        agent_ticket(today_date,agent_pnr,agent_selected_reservation,agent_distance,fare,agent_source,agent_destination)
                        
                    elif agent_selected_reservation in ["AC 2 Tier","2A"]:
                        fare=2.12
                        agent_ticket(today_date,agent_pnr,agent_selected_reservation,agent_distance,fare,agent_source,agent_destination)
                        
                    elif agent_selected_reservationin in ["AC First Class","1A"]:
                        fare=3.52
                        agent_ticket(today_date,agent_pnr,agent_selected_reservation,agent_distance,fare,agent_source,agent_destination)
                    else:
                        print("No trians found!!!!")
                        exit(0)
                
            
                case 2 | "TICKET MANAGEMENT":
            
                    print("DATA BASE IS REQUIRED")
                
                case 3 | "TRAIN INFORMATION":
                    print("The available Trains are....")
                    print(df2["Train_names"])
                
                case _:
                    print("Invalid selection!!!!") 
    
    case 2:
        user,password=customer_login()
        if((customer_df["Username"]==user) &(customer_df["Password"]==password)).any():
            print("WELOME BACK!!!")
            print("",customer_df.loc[(customer_df["Username"]==user) &(customer_df["Password"]==password),"Customer_Name"].values[0])
        else:
            print("Wrong credentials try again!!!")
            exit(0)
        while (1):
            print("CUSTOMER DASHBOARD \n")
            print(" 1. Ticket Booking\n 2. Train search\n 3. Food Booking")
            customer_selection=int(input("Enter your selection :"))
            match customer_selection:
                case 1 | "Ticket Booking" :
                    print("Enter the source and destination to Book your Ticket !!!\n")
                    print(df.Station_Name)
                    customer_source=input("Enter the source:")
                    customer_destination=input("Enter the destination:")
                    if((df1["Source_Station"]==customer_source) & (df1["Destination_Station"]==customer_destination)).any():
                        customer_trains=df1.loc[(df1["Source_Station"]==customer_source) & (df1["Destination_Station"]==customer_destination),"Train_Name"].values
                        print("Available trains List: \n")
                        for train in customer_trains:
                            print(train)
                    user_selected_train=input("\nEnter the train name to Book Ticket:")
                    if (df1["Train_Name"]==user_selected_train).any():
                        customer_distance=df1.loc[(df1["Source_Station"]==customer_source) & (df1["Destination_Station"]==customer_destination) & (df1["Train_Name"]==user_selected_train),"Approx_Distance_KM"].values[0]
                        print(df3.loc[df3["Train Name"]==user_selected_train,"Reservation Class"])
                        customer_selected_reservation=input("\nEnter the Reservation to book :")
                    else:
                        print("You Enter the wrong train name!!!")
                        exit(0)
                    if customer_selected_reservation in ["General","GN"]:
                        fare=0.35
                        customer_ticket(today_date,customer_pnr,customer_selected_reservation,customer_distance,fare,customer_source,customer_destination)
                        
                    elif customer_selected_reservation in ["Second Sitting","2S"]:
                        fare=0.35
                        customer_ticket(today_date,customer_pnr,customer_selected_reservation,customer_distance,fare,customer_source,customer_destination)
                        
                    elif customer_selected_reservation in ["Sleeper","SL"]:
                        fare=0.60
                        customer_ticket(today_date,customer_pnr,customer_selected_reservation,customer_distance,fare,customer_source,customer_destination)
                        
                    elif customer_selected_reservation in ["AC Chair Car","CC"]:
                       fare=1.22
                       customer_ticket(today_date,customer_pnr,customer_selected_reservation,customer_distance,fare,customer_source,customer_destination)
                        
                        
                    elif customer_selected_reservation in ["AC 3 Tier","3A"]:
                        fare=1.50
                        customer_ticket(today_date,customer_pnr,customer_selected_reservation,customer_distance,fare,customer_source,customer_destination)
                        
                    elif customer_selected_reservation in ["AC 2 Tier","2A"]:
                        fare=2.12
                        customer_ticket(today_date,customer_pnr,customer_selected_reservation,customer_distance,fare,customer_source,customer_destination)
                        
                    elif customer_selected_reservation in ["AC First Class","1A"]:
                        fare=3.52
                        customer_ticket(today_date,customer_pnr,customer_selected_reservation,customer_distance,fare,customer_source,customer_destination)    
                    else:
                        print("Wrong Reservation selection!!!!")
                case 2 | "Ticket Booking":
                    print("Welcome to Train search !!!")
                    print(df.Station_Name)
                    customer_source=input("Enter the source:")
                    customer_destination=input("Enter the destination:")
                    if((df1["Source_Station"]==customer_source) & (df1["Destination_Station"]==customer_destination)).any():
                        customer_trains=df1.loc[(df1["Source_Station"]==customer_source) & (df1["Destination_Station"]==customer_destination),"Train_Name"].values
                        print("Available trains List: ")
                        print("\n")
                        for train in customer_trains:
                            print(train)
                    else:
                        print("You Entered a Wrong Source or destination!!!")        
                        exit(0)
                    
                case 3 | "Food Booking":
                    print("Welcome to Food Booking....")
                    print(df2["Train_Name"])
                    food_train=input("Enter your train name to Book food :")
                    if(df2["Train_Name"]==food_train).any():
                        print("The Menu :\nVeg Biryani - ₹120\n","Paneer Biryani - ₹150\n","Egg Biryani - ₹130\n","Chicken Biryani - ₹180\n","Chicken Dum Biryani - ₹200\n","Mutton Biryani - ₹250\n","Special Chicken Biryani - ₹220\n","Veg Pulao - ₹100\n","Jeera Rice - ₹90\n","Curd Rice - ₹80\n")
                        food_selection=input("Enter your selection: ")
                        print("Your Booked items: ",food_selection)
                        food_edit=int(input("Enter 1 to Confirm and 2 to edit the Ordered food :"))
                    if food_edit==1:
                        print("your Order will be delived with in the 15 min\n Thankyou for understanding\nPayment should be done to the delivery agent")
                    elif food_edit==2:
                        print("Edit your order")
                        print("The Menu :\nVeg Biryani - ₹120\n","Paneer Biryani - ₹150\n","Egg Biryani - ₹130\n","Chicken Biryani - ₹180\n","Chicken Dum Biryani - ₹200\n","Mutton Biryani - ₹250\n","Special Chicken Biryani - ₹220\n","Veg Pulao - ₹100\n","Jeera Rice - ₹90\n","Curd Rice - ₹80\n")
                        food_selection=input("Enter your selection:")
                        print("Your order is confirmed and delivered with in 15 min\n Thank you for understanding")
                    else:
                        print("Wrong slection!!!")
            
                case _:
                    print("Invalid choice!!!")
                    exit(0)
                
    case 3:
        customer_choice=int(input("Enter 1 for Agent registration 2 for Customer Registration :"))
        match customer_choice:
            case 1:
                print("Welcome to Agent Registration")
                name=input("Enter the name :")
                username=input("create your username :")
                password=input("create your password :")
                phonenumber=input("Enter your phone number:")
                email=input("Enter the Email id:")
                staion=input("Enter the location:")
                new_data={
                    "Agent_Name":name,
                    "Username":username,
                    "Password":password,
                    "Phone_Number":phonenumber,
                    "Email":email,
                    "Station":staion
                    }
                agent_df.loc[len(agent_df)]=new_data  
                agent_df.to_excel(r"/storage/emulated/0/Download/Agent_Details.xlsx")
                print("Your registration Was Sucessful")
                print("Try to Login!!")
                exit(0)
            case 2:
                print("Welcome to Customer Registration.....")
                name=input("Enter the name :")
                username=input("create your username :")
                password=input("create your password :")
                phonenumber=input("Enter your phone number:")
                email=input("Enter the Email id:")
                new_data={
                    "Customer_Name":name,
                    "Username":username,
                    "Password":password,
                    "Phone_Number":phonenumber,
                    "Email":email,
                    }
                customer_df.loc[len(agent_df)]=new_data  
                customer_df.to_excel(r"/storage/emulated/0/Download/Customer_Login_Details.xlsx")    
                print("Your registration Was Sucessful")
                print("Try to Login!!")
                exit(0)
            case _:
                print("Invalid choice!!!")
                
    case 4:
        print("Welcome to Support")
        name=input("Enter the name :")
        phone_number=input("Enter your phone number :")
        problem=input("Enter your problem :")
        exit(0)
     
    case _:
        print("Invalid selection!!!")