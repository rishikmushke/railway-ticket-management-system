Railway Ticket Booking Management System

Project Description

The Railway Ticket Booking Management System is a menu-driven Python application designed to manage basic railway booking operations. It provides separate login and registration options for agents and customers. Users can search for trains, select reservation classes, calculate ticket fares and generate ticket details. Customers can also book food items during their journey.

Technologies Used

- Python
- Pandas
- NumPy
- Excel

Python Concepts Used

- Functions
- Conditional Statements
- Match-Case
- Loops
- User Input and Output
- Random Number Generation
- Date and Time Handling
- File Handling using Pandas

Features

1. Agent Login

- Agent authentication using Excel records.
- Separate agent dashboard.
- Train ticket booking.
- Train information.

2. Customer Login

- Customer authentication using Excel records.
- Separate customer dashboard.
- Train search.
- Ticket booking.
- Food booking.

3. Registration

- Agent registration.
- Customer registration.
- Collects name, username, password, phone number and email.
- Stores registration details in Excel files.
- Agent registration also collects station/location.

4. Train Ticket Booking

- Source and destination station selection.
- Displays available trains for the selected route.
- Reservation class selection.
- Distance-based fare calculation.
- Generates ticket details with a PNR number.

5. Reservation Classes

- General (GN)
- Second Sitting (2S)
- Sleeper (SL)
- AC Chair Car (CC)
- AC 3 Tier (3A)
- AC 2 Tier (2A)
- AC First Class (1A)

6. Food Booking

- Displays available train names.
- Provides a food menu with prices.
- Allows customers to select and edit food orders.
- Provides order confirmation.

7. Support

- Collects customer name, phone number and problem description.

Excel Files Used

1. "South_Central_Railway_With_Direct_Train_Names.xlsx" – Station information.
2. "South_Central_Railway_With_Direct_Train_Names (3).xlsx" – Contains:
   - Source_Destination sheet
   - Train_Examples sheet
   - Fare sheet
3. "Agent_Details.xlsx" – Agent login and registration details.
4. "Customer_Login_Details.xlsx" – Customer login and registration details.

Required Python Libraries

Install the required libraries using:

pip install pandas numpy openpyxl

How to Run

1. Install Python and the required libraries.
2. Place the Excel files in the specified folder.
3. Update the Excel file paths according to your system.
4. Run the Python program.
5. Select an option from the main menu.
6. Login or register as an agent or customer.
7. Use the available dashboard options.

Project Limitations

- Ticket management and cancellation are not implemented.
- Payment processing is not implemented.
- Ticket details are displayed but are not stored in a permanent booking database.
- Food orders are not stored permanently.
- The application uses Excel files for data storage.

Future Enhancements

- Implement PNR-based ticket management.
- Add ticket cancellation.
- Store booking history.
- Implement seat availability management.
- Add email-based booking confirmation.
- Develop a graphical user interface.
