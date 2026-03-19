def rw_common(list1,list2):
    for i in list1:
        if i in list2:
            list1.remove(i)
            list2.remove(i)
            return True
    return False

def play_flames():
    name1 = input("Enter first name: ").lower().replace(" ","")
    name2 = input("Enter second name: ").lower().replace(" ","")
    
    letters1 = list(name1)
    letters2 = list(name2)

    while rw_common(letters1 , letters2):
        pass

    remaining_count = len(letters1) + len(letters2)
    print(f"Remaining letters: {remaining_count}")

    flames = ['Friends' ,'Lovers' ,'Affection' ,'Marriage' ,'Enemies' ,'Siblings']
    while len(flames) > 1:
        index = (remaining_count % len(flames)) - 1
        if index >= 0:
            eliminated = flames.pop(index)
            flames = flames[index:] + flames[:index]
        else:
            flames.pop()

    print(f"Accused Relationship ;) = {flames[0]}")

play_flames()