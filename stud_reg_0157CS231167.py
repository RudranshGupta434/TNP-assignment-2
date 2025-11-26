details={}

passwd={}

def register(enroll):
    details[enroll]=[]
    
    name=input("enter your name")
    details[enroll].append(name)
    pswd=input("enter your password")
    details[enroll].append(pswd)
    fname=input("enter your father name")
    details[enroll].append(fname)
    mname=input("enter your mother name")
    details[enroll].append(mname)
    age=int(input("enter your age"))
    details[enroll].append(age)
    sem=int(input("enter your sem"))
    details[enroll].append(sem)
    br=input("enter your br")
    details[enroll].append(br)
    sec=input("enter your sec")
    details[enroll].append(sec)
    roll=int(input("enter your classRoll"))
    details[enroll].append(roll)
    mb=input("enter your mb")
    details[enroll].append(mb)
    cgpa=float(input("enter your cgpa"))
    details[enroll].append(cgpa)
    fee=input("enter your fee status True/False")
    details[enroll].append(fee)

    print ("registration successfull")

def viewProfile():
    enroll=input("enter ur enrollment")
    print(details[enroll])

def updateProfile():
    enroll=input("enter ur enrollment")
    print(
        "0 for name",
        "1 for password",
        "2 for fname",
        "3 for mname",
        "4 for age",
        "9 for mb",
    )
    ls=[0,1,2,3,4,9]
    up=int(input("enter your choice to update"))
    if up in ls:
        change=input("enter updated value")
        details[enroll][up]=change

def logout():
    print("logout successful")

def choice():
    print(
        "1 for register",
        "2 for login",
        "3 for show profile",
        "4 for update profile",
        "5 for log out",
        "6 for exit"
    )
    ch=int(input("enter your choice"))
    match ch:
        case 1:
            cr8credentials()
        case 2:
            login()
        case 3:
            viewProfile()
        case 4:
            updateProfile()
        case 5:
            logout()
        case 6:
            exit
    
    
def login():
    enroll=input("enter ur enrollment")
    pw=input("enter your password")
    if(details[enroll][2]==pw):
        print("login successfull")
    choice()

def cr8credentials():
    enroll=input("enter your enrollment / NA")
    if (enroll in details.keys()):
        print(f"welcome {details[enroll][1]}")
    else: register(enroll)
    login()

cr8credentials()
        

