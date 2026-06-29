Task_list = []

def add_Task(add_list):
    print('\n')
    print('=' * 50)
    print('Her we was in Add Task Option we Have Some Comment To You .')
    print('First : To Add Tasks To Your Task List Just Type The Task You Want To Add .')
    print('Second : To Exit To main option Just Type E .')
    print('_' * 50)
    print('_' * 50)
    print(f'This is Your Task List Now {add_list} .')
    while True :
        User_input = input('What Task Do You Want To Add : ').lower()
        if User_input == "" :
            print('Please Type Something. ')
            continue
        elif User_input == "e" :
            return
        else :
            add_list.append(User_input)
            print(f'the task has been added :  {User_input} . ')
            print(f'this is your list now {add_list} .')
            print('_' * 50)
            print('_' * 50)

#_______________________________________________________________________________________


            





def delete_Task(delete_list):
    print('\n')
    print('=' * 50)



    print('if you want to delete spesifc Task type s')
    print('If you Want to delete The last task has been add type l')
    print('if You want to exit type t')
    print('=' * 50)

    while True :
        if not delete_list :
            print('You have Not Tasks In List. ')
            return

        User_input = input('Give me Your Option  (s - l - t) : ').lower()
        if User_input not in [ 's' , 'l' , 't' ] :
            print('Please Try Anuther option . ')
            continue

        if User_input == '' :
            print('Please Select an option .')
            continue

        if User_input == 's' :
            int_user = int(input(f'What Task do You Want To delet it {delete_list}\nGive Me Number Between (1-{len(delete_list)}): ')) 
            if 1 >= int_user < len(delete_list) :
                delete_list.pop(int_user + 1)
                print(f'\n')
                print('=' * 50)
                print('Task Has Been Deleted !')
                print(f'Your Task List Now {delete_list} .')
                print('=' * 50)
                print('\n')

        elif User_input == 'l' :
            delete_list.pop() 
            print('=' * 30)
            print('Done! The Last Task Has been Removed')
            print(f'Your List Now {delete_list}')
        
        elif User_input == 't' :
            return






def show_task(show_list):
    print('\n')
    print('=' * 50)
    print('\n')
    print(' Your Task List')
    print(f'{show_list}')
    print('\n')
    print('=' * 50)
    print('\n')
    return

def exit_from():
    quit()


def main():
    print('\n')
    print('=' * 50)
    print('Task Maneger ')
    print('=' * 50)
    print('\n')
    print('Welcom! to Task Maneger App Chose one of These .')
    while True :
        print('1: Add option ! ')
        print('2: Delete Option !')
        print('3: Show tasks Option !')
        print('4: exit Option !')
        input_user = input('Chose One of THe option (1-4) :')
        if input_user == "" :
            print('Please Chose One of The option !')
            continue
        if input_user not in ['1' , '2' , '3' , '4' ] :
            print('Please Chose One of The option !')
            continue
        if input_user == '2' and not Task_list :
            print('You Should Add Tasks TO delete it .')
            continue
        elif input_user == '1' :
            add_Task(Task_list)
        elif input_user == '2' :
            delete_Task(Task_list) 
        elif input_user == '3' :
            show_task(Task_list)
        elif input_user == '4' :
            exit_from()

            


        

main()

# By : Yasin Khalid
    

    



 