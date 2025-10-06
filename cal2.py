def show_details(**info):
    for key, value in info.items():
        print(f"{key}: {value}")

show_details(name="Alice", age=25, city="Paris")
show_details(name="Ale", age=20, city="London", profession="Engineer")