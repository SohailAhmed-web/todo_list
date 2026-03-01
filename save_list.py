def save_tasks(tasks, filename):     
    with open(filename, 'w') as file:         
        for task in tasks:  
            file.write(task + '\n')  
tasks = ['Task 1', 'Task 2'] 
save_tasks(tasks, 'tasks.txt') 