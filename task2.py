def load_data(path: str):
    try:
        with open(path, 'r')as file:
            #return file.readlines()
            return [el.strip() for el in file.readlines()]
    except FileNotFoundError:
        print("File not found")
        return []

def get_cats_info(path):
    raw_data = load_data(path)

    all_info = []
    for cat in raw_data:
        id, name, age = cat.split(',')
        all_info.append({
            "id": id,
            "name": name,
            "age": age
        })
    return all_info
    

print(get_cats_info("task2_file"))
