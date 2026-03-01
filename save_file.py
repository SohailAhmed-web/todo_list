def save_to_file(filename, data):     
    with open(filename, 'w') as file:  
        file.write(data)  
save_to_file('save.txt', 'This data will be saved in the file.')  