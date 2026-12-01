task = []
Incompleted_tasks = []
new_id = 1
Level = ["high", "medium", "low"]
point_counter = 0



def read_text(prompt):
    '''error handling function to combat the user leaving a field empty so when the task is returned there is no blank spaces'''
    value = input(prompt).strip()
    while value == "":
        print("This field cannot be blank.")
        value = input(prompt).strip()
    return value


def read_priority():
    '''error handling function to combat user entering a priority level that is not high, medium or low'''
    Priority = input("Enter priority Level (High, Medium, Low): ").strip()
    while Priority.lower() not in Level:
        Priority = input("Invalid priority. Enter again: ").strip()
    return Priority



def read_number(prompt, low, high):
    '''function for error handling. It checks if the user entered a whole number within our specified range. If Invalid, then the user will keep being prompted, if not then it will return and start the action'''
    while True:
        answer = input(prompt).strip()
        valid = len(answer) > 0 and len(answer) <= 4
        for digit in answer:
            if digit not in "0123456789":
                valid = False
                break
        if valid:
            number = int(answer)
            if number >= low and number <= high:
                return number
        print(f"Invalid entry. Enter a whole number from {low} to {high}.")



def read_due_date():
    '''This is the function to enter the due date. It also handles basic date validation by assuming the last day of the month is the 31st while if the month is in the following sequence
    then it would set that day to the 30th, we also took into account for leap years where we manually found the next leap year (2028) and from there if its a leap year than the last day would be the 29th rather than the 28th
    Lastly, we make one simple check to see if the day is greater than the last day where we would tell the user to enter the correct day.'''
    month = read_number("Enter Month (MM): ", 1, 12)
    day = read_number("Enter Day (DD): ", 1, 31)
    year = read_number("Enter Year (YYYY): ", 2026, 2100)

    last_day = 31
    if month in [4, 6, 9, 11]:
        last_day = 30
    elif month == 2:
        last_day = 28
        leap_year = 2028
        while leap_year < 2100:
            if leap_year == year:
                last_day = 29
                break
            leap_year += 4

    if day > last_day:
        print(f"That month has {last_day} days.")
        day = read_number("Enter the day again: ", 1, last_day)
    return f"{month:02d}/{day:02d}/{year}"


def ad1d_task():
    '''This function takes the user's input and stores it in a dictionary using key-value pairs. The dictionary is then appended to both the task and incomplete task lists. 
    Each assignment is given a unique ID for later use when searching for assignments.'''
    global new_id

    
    add_Task = read_text("Enter your task: ")
    Course = read_text("Enter course: ")
    Due_date = read_due_date()
    Priority = read_priority()

    To_Do = {
        "id": new_id,
        "Task": add_Task,
        "course": Course,
        "Due Date": Due_date,
        "Priority": Priority,
        "Completed": False
    }
    task.append(To_Do)
    Incompleted_tasks.append(To_Do)
    print("Task added!")
    new_id += 1


def completeTask():
    '''Gives the user list of tasks, and gives him the option to choose which task to complete from there it searches through that task and changes the completion status to True if it has not been finished
    or would just tell the user the assignment was completed. It removes the assignment from incompleted assignment list aswell and adds a point to the point counter.
    '''
    global point_counter

    Show_Task()
    if len(task) == 0:
        return
    com_task = read_number("Mark a task completed? (1: yes, 0: no): ", 0, 1)
    if com_task == 1:
        t = choose_task()
        if not t:
            return
        if t["Completed"] == False:
            t["Completed"] = True
            point_counter += 1
            Incompleted_tasks.remove(t)
            print("Assignment completed! You earned 1 point.")
        else:
            print("Assignment has already been completed.")


def IndexFun(x):
    '''This function determines the sorting order of assignments, with high priority first, medium second, and low third. It is passed into the key argument of the sort
      method to determine how the list should be ordered.'''
    return Level.index(x["Priority"].lower()) # .index (acessing index of high medium and low) x['Priority'] means we acess the list and take the value from the key, and lower to prevent case sensitive errors


def print_task(t):
    '''a function that will be used to display the assignments in a organized manor rather than being a full on list with multiple dictionaries'''
    status = "Unfinished"
    if t["Completed"]:
        status = "Finished"
    print(f"ID {t['id']} | {t['Task']} | {t['course']} |",
          f"Due {t['Due Date']} | {t['Priority']} | {status}")


def Show_Task():
    '''So the show task is basically printing the list based on the priority level. Got stuck for a while trying to think of an algorthim and searched up on w3schools
    basically key=IndexFun is another parameter for sort and is where you can set a specific ordering based on a different function you used, similar to reverse=True'''
    task.sort(key=IndexFun)
    
    if len(task) == 0:
        print("No assignments added yet")
    for t in task: # prints our tasks line after line
        print_task(t)
    viewPoints()


def viewPoints():
    '''View points just takes the amount of points the user has accumulated'''
    print(f"currently you have {point_counter} point/points")


def incomplete_Tasks():
    '''This function follows the same core idea as the Show_Task function and just recycles the same idea where it just takes the Incompleted tasks and sorts them by priority level
    and prints each one'''
    print("Incomplete tasks: ")
    Incompleted_tasks.sort(key=IndexFun)
    if len(Incompleted_tasks) == 0:
        print("No unfinished assignments")
    for t in Incompleted_tasks:
        print_task(t)


def choose_task():
    #function to search by id and return the the task with the correct id searched.
    if len(task) == 0:
        return
    choose = input("Choose a task ID: ").strip()
    for t in task:
        if choose == f"{t['id']}":
            return t
    print("Assignment not found")



def remove_task():
    '''This function calls choose_task() to find an assignment by its ID. It removes the assignment from the main task list and, if it is unfinished, removes it from the incomplete task list as well.'''
    Show_Task()
    t = choose_task()
    if not t:
        return
    if t in Incompleted_tasks:
        Incompleted_tasks.remove(t)
    task.remove(t)
    print("Task removed!")



def edit_task():
    '''Uses a list called fields to generalize what the user picks. Depedning on user input it will send the user to a different function which will edit the task directly and change the field. It will set that new dictionary key with a new value
    '''
    Show_Task()
    t = choose_task()
    if not t:
        return

    fields = ["Task", "course", "Due Date", "Priority"]
    print("1. Task   2. Course   3. Due Date   4. Priority")
    choice = read_number("Choose a field to edit: ", 1, 4)
    field = fields[choice - 1]
    if field == "Due Date":
        value = read_due_date()
    elif field == "Priority":
        value = read_priority()
    else:
        value = read_text(f"Enter new {field}: ")

    t[field] = value
    print("Task updated!")



def recommend_task():
    '''Reccomends the best task with High being the number one task being reccomended but if there are no High priority tasks then it would take the next one in line using our function sort 
    so if there were no high priority than would be medium, if not medium then low'''
    if len(Incompleted_tasks) == 0:
        print("No unfinished assignments")
        return

    best = Incompleted_tasks[0]
    for t in Incompleted_tasks:
        if IndexFun(t) < IndexFun(best):
            best = t
        elif IndexFun(t) == IndexFun(best) and t["id"] < best["id"]: #if the priority is equal the the highest priority index and is lest than the highest index before
            best = t
    print("Recommended task:")
    print_task(best)


def main():
    '''This is the main menu where the user chooses an option.'''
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

        
        action = read_number("Choose an action: ", 1, 9) #calls the function at the very top to keep the user entering a number between 1-9 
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
        
        elif (action == 2):
            remove_task()
        elif (action == 6):
            edit_task()
        elif (action == 7):
            recommend_task()


main()


''''
AI USE:
We used AI in the coding stage to help figure out how to write the editing task and recommend the task function. We already had the code for both but the editing task was a little 
challenging so I used AI suggestions on how to tackle the problem and would write the code based on what we thought was right and what AI was suggesting which helped us overcome the problem. 
I would say the AI was a little misleading in the fact that it tried to add some calendar feature when there was already a working system for typing in due dates so there really was no need to
 use a calendar import. It was helpful with its suggesting in how to overcome problems and then using that logic to tackle it ourselves with our knowledge from class and also helped us learn how 
 to tackle similar problems in the future especially with when recommending task and both task tie in priority AI helped me understand a way to recommend what came first despite them having the
   same priority.
'''