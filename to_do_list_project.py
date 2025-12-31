import json
from datetime import date
today = date.today()
print(today)
print("-----WHELCOME TO TO-DO-TODAY------")
to_do_list={}
def show_list():
    with open("to_do_list.json","r+") as f:
        f.seek(0)
        data=f.read()
        print(data)
def add_tsk():
    tsk=input("Enter your task: ")
    time=input("enter how much time you wanna spend on it:")
    file_content=to_do_list.update({tsk:time})
    with open("to_do_list.json","w") as f:
        json.dump(to_do_list,f, indent=4)
def dlt_task():
    del to_do_list[input("Enter your task to dlt")]
    print(to_do_list)
while True:
    print("Press 1 for show  your To-do-list")
    print("Press 2 for adding task in your to_do_list")
    print("Press 3 for delete any task from your To-do-list")
    print("press q for exit")
    usr_choice=input("Enter your choice:")
    if usr_choice=="q":
        print("your to do list finally save")
        break
    if usr_choice=="1":
        show_list()
    elif usr_choice=="2":
        add_tsk()
    elif usr_choice=="3":
        dlt_task()
    else:
        print("invalid value")
    
           