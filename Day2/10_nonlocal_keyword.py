def service_counter():

    completed_services = 0

    def complete_service():
        nonlocal completed_services
        completed_services += 1
        print("Completed Services:", completed_services)

    complete_service()
    complete_service()
    complete_service()


service_counter()