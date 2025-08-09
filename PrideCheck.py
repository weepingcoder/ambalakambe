while True:
    user_input = input("Full name(or 'stop to quit'): ").lower().strip()

    responses = [
        (["paul john gillo", "jong", "plymrph", "polymorph"], "bading ampota"),
        (["timothy john cordero", "viper", "viperil"], "bading ampota"),
        (["bryan beffrey senga", "tisoy", "suy", "weepingforest"], "ang pogi naman nun"),
    ]    

    
    if user_input == "stop":
        print("bye bading!")
        break

    if not user_input:
        print("Please enter a name. BOBO!")
        continue

    for names, response in responses:
        if user_input in names:
            print(response)
        else:
            print("sino un?")
            break