'''
Return the list of dictionaries with cat info (id, name, age)
'''

def get_cats_info(path):
    try:
        cats_info = []

        with open(path, 'r', encoding='utf-8') as file:
            # better approach for memory usage than in prev task
            for cat in file:
                cat_data = cat.strip().split(',')

                # check if all required fields are present in the line
                if len(cat_data) != 3:
                    continue

                cat_info = {
                    "id": cat_data[0],
                    "name": cat_data[1],
                    "age": cat_data[2]
                }
                cats_info.append(cat_info)

        return cats_info
    except (FileNotFoundError, IOError):
            print('File not found or cannot be read')
            return []

# cats_info = get_cats_info("path/to/cats_file.txt")
cats_info = get_cats_info("cats_file.txt")
print(cats_info)