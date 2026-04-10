import mysql.connector as x 

y = x.connect(host='localhost', user='root', password='1234', database='abc') 
cur = y.cursor() 

# code for the menu driven part 
def main_menu(): 
    print("------------------MAIN MENU-----------------------") 
    print("\t\t1.Login") 
    print("\t\t2.Create Account") 
    print("\t\t3.Exit") 

    a = int(input("\t\tenter the choice to continue: ")) 

    if a == 1: 
        login() 
    elif a == 2: 
        create_account() 
    elif a == 3: 
        return 
    else: 
        print("Please enter a valid code, to try again press enter key") 
        input() 
        main_menu() 


# create the account 
def create_account(): 
    print("\t\t\tCREATE ACCOUNT") 
    em = input("\t\tPlease enter your email id: ") 
    pswd = input("\t\tenter the password: ") 
    name = input("\t\tenter your name: ") 

    q = '''create table if not exists guest(
        e_mail varchar(20),
        password varchar(20),
        name varchar(20)
    );''' 
    cur.execute(q) 
    y.commit() 

    # checking if the account already exists 
    q = "SELECT * FROM guest WHERE e_mail = %s;" 
    cur.execute(q, (em,)) 
    b = cur.fetchone() 

    if b == None: 
        q = 'insert into guest values(%s,%s,%s);' 
        cur.execute(q, (em, pswd, name)) 
        y.commit() 
        print("The account has been created successfully") 
        input() 
        login() 
    else: 
        print("Account already exists press 1 to login \n2 to try again \n3 to exit") 
        c = int(input("enter your choice: ")) 

        if c == 1: 
            login() 
        elif c == 2: 
            create_account() 
        elif c == 3: 
            return 
        else: 
            print("Invalid input, Press enter to try again") 
            input() 
            create_account() 


# login 
def login(): 
    print("\t\t\tLOGIN") 
    em = input("\t\tEnter your email id: ") 
    pswd = input("\t\tEnter the password: ") 

    q = 'select * from guest where e_mail=%s;' 
    cur.execute(q, (em,)) 
    k = cur.fetchone() 

    if k == None: 
        print("Account not found \n1.login again \n2.Create a new account \n3.retry") 
        d = int(input("enter the choice: ")) 

        if d == 1: 
            login() 
        elif d == 2: 
            create_account() 
        elif d == 3: 
            return 
        else: 
            print('Invalid input, Press enter to try again') 
            input() 
            login() 
    else: 
        if k[1] == pswd: 
            print(f"logged in successfully, welcome back {k[2]}") 
            detail = {"em": k[0], "pswd": k[1], "username": k[2]} 
            menu(detail) 
        else: 
            print("Wrong password! Press enter to try again") 
            input() 
            login() 


# booking the tickets 
def book(detail): 
    print("BOOKING HOTELS") 

    q = '''create table if not exists HOTEL(
        email varchar(20),
        username varchar(20),
        hotel_code char(20),
        checkin date,
        checkout date
    );''' 
    cur.execute(q) 
    y.commit() 

    print("\t\t\tHOTEL BOOKINGS") 
    print("\t\tPlease Select from the Below HOTELS") 
    print("HOTEL CODE  HOTEL NAME   PRICE       RATING") 
    print("111         RADISSION    Rs.10,000   5 STAR") 
    print("112         HOLIDAY INN  Rs.8,500    4 STAR") 
    print("113         WELCOME      Rs.6,750    4 STAR") 
    print("114         THE FERN     Rs.11,000   7 STAR") 
    print("115         TAJ VIVANTA  Rs.20,000   7 STAR") 

    w = int(input("enter hotel code: ")) 

    if w in [111,112,113,114,115]: 
        a = input("enter the check in date (YYYY-MM-DD): ") 
        b = input("enter the check out date (YYYY-MM-DD): ")        

        q = 'insert into hotel values(%s,%s,%s,%s,%s);' 
        cur.execute(q, (detail["em"], detail["username"], w, a, b)) 
        y.commit() 

        print("Congratulations your booking is successful") 
        menu(detail) 
    else: 
        print("Please enter a valid code, press enter to retry") 
        input() 
        return book(detail) 


# menu for the login details 
def menu(detail): 
    print("SELECT AN OPTION") 
    print("1.Book tickets") 
    print("2.Exit") 

    f = int(input("enter your choice: ")) 

    if f == 1: 
        book(detail) 
    elif f == 2: 
        return 
    else: 
        print("Not Valid input, press enter to try again") 
        input() 
        return menu(detail) 


main_menu()
