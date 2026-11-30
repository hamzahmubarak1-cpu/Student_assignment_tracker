task = [] 
# completedTask = [] originally used for the completed task function, will be deleted if not needed
Incompleted_tasks = []
new_id = 1
Level = ["high","medium","low"]

point_counter = 0
def ad1d_task():
    '''This function basically takes the following values and adds to a dictionary, and from there I basically used 
    while loops for validation, This part is complete and fully works as inteded. '''
    global new_id
    add_Task = input("Enter your task: ")
    Course = input("Enter course: ")
    Due_dateM = int(input("Enter Month (MM): "))
    Due_dateD = int(input("Enter Day (DD): "))
    Due_dateY = int(input("Enter Year (YYYY): "))
    Priority = input("Enter priority Level (High, Medium, Low): ")

    while Priority.lower() not in ["high", "medium", "low"]:
        Priority = input("Invalid priority. Enter again: ")

    while add_Task.strip() == "":
        add_Task = input("Invalid task. Enter your task again: ")

    while Course.strip() == "":
        Course = input("Invalid Course. Enter your Course again: ")

    while Due_dateM < 1 or Due_dateM > 12:
        Due_dateM = int(input("Invalid month. Enter again: "))

    while Due_dateD < 1 or Due_dateD > 31:
        Due_dateD = int(input("Invalid day. Enter again: "))

    while Due_dateY < 2026 or Due_dateY > 2100:
        Due_dateY = int(input("Invalid year. Enter again: "))

    Due_date = f"{Due_dateM:02d}/{Due_dateD:02d}/{Due_dateY}"
    To_Do = {
    
        "id": new_id,
        "Task":  add_Task,
        "course": Course,
        "Due Date": Due_date,
        "Priority": Priority,
        "Completed": False
        
    }
    
    task.append(To_Do)
    Incompleted_tasks.append(To_Do)
    print("Task added!")
    new_id+=1
def completeTask():
    '''Completing task function where it basically gives the tasks at hand and basically you mark one off by typing the id
        What works is setting the completion to True, and adding to the points, and also getting rid of the assignment. 
    '''
    global point_counter
    
    print(task)
    com_task = int(input("The tasks you have are given above, would you like to mark one off? (1: yes, 0:no): "))
    if com_task == 1:
        choose = int(input("Choose From the task ID to mark completed assignment:"))
        if len(task) == 0:
            print("No assignment was created!")
            return
        for t in task:
            if t['id'] == choose and t['Completed'] == False :
                t['Completed'] = True
                point_counter +=1
                Incompleted_tasks.remove(t)
                break
            elif t['Completed'] == True and t['id'] == choose:
                print("Assignment has already been completed.")
                break
        else:
            print("ID Does not exist")
            
def IndexFun(x):
    '''what happens here is that it will look into the list name level and essentially search the index for the priority level at that key, we already set a list for the priority level 
    which was ordered in descending order. So all this doing is finding the index of each word and assigns them an index to be sorted in the Show_task/Incompleted task functions. The .lower() was used as a precautionary to make
    sure every word was case sensitive'''
    return Level.index(x['Priority'].lower())

def Show_Task():
    '''So the show task is basically returning the list based on the priority level. Got stuck for a while trying to think of an algorthim and searched up on w3schools 
    basically key=lenFun is another parameter for sort and is where you can set a specific ordering based on a different function you used, similar to reverse=True'''
    task.sort(key=IndexFun)
    print(task)
    viewPoints()

def viewPoints():
    '''View points just takes the amount of points the user has accumulated'''
    print(f"currently you have {point_counter} point/points")

def incomplete_Tasks():
    '''This function follows the same core idea as the Show_Task function and just recycles the same idea where it just takes the Incompleted tasks and sorts them by priority level 
    and uses the len'''
    print("Incomplete tasks: ")
    Incompleted_tasks.sort(key=IndexFun)
    print(Incompleted_tasks)
def main():
    '''This is the main menu where the user whill choose his options, we still need to add a couple more like Recommend Task, View Points,Reward Point System to the main
    menu. '''
    flag = True

    while flag:
        print("===== TO-DO LIST =====")
        print("1. Add Task")
        print("2. Remove Task")
        print("3. Complete Task")
        print("4. Show Tasks")
        print("5. Show Incomplete Tasks")
        print("6. Edit Task")
        print("7. Recommend Task")
        print("8. View Points")
        print("9. Exit")

        action = int(input("Choose an action: "))
        if action == 9:
            flag = False
        elif (action == 1):
            ad1d_task()
        elif (action == 4):
            Show_Task()
        elif (action == 3):
            completeTask()
        elif (action == 8):
            viewPoints()
        elif (action == 5):
            incomplete_Tasks()
        

main()

