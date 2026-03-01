def load_tasks(filename):
    with open(filename, 'r') as file:
        return file.read().splitlines()
tasks = load_tasks('tasks.txt')
print(tasks)