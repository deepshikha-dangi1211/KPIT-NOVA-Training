service_tasks = ["Oil Change", "Brake Check", "Tyre Check"]

# Display original list
print("Original:", service_tasks)

# Add an element
service_tasks.append("Battery Check")
print("After append:", service_tasks)

# Insert an element
service_tasks.insert(1, "Engine Check")
print("After insert:", service_tasks)

# Remove an element
service_tasks.remove("Brake Check")
print("After remove:", service_tasks)

# Access an element
print("First task:", service_tasks[0])

# Find length
print("Total tasks:", len(service_tasks))