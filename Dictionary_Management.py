dictionary={}
while True:
    print("\n Dictionary Management System")
    print("1.  Add a word")
    print("2.  Search for Meaning")
    print("3.  Display All Words")
    print("4.  Update Meaning")
    print("5.  Delete Word")
    print("6.  Exit")
    choice=input("Enter your choice: ")

    if choice=="1":
        word=input("Enter the word: ").lower()
        meaning=input("Enter the meaning: ")
        dictionary[word]=meaning
        print("Word Added Successfully!") 

    elif choice=="2":
        word=input("Enter the word to search: ").lower()
        if word in dictionary:
            print("Meaning:",dictionary[word])
        else:
            print("Word not found in the dictionary.")

    elif choice=="3":
        if dictionary:
            print("Words and their meanings:")
            for word,meaning in dictionary.items():
                print(f"{word}:{meaning}")
        else:
            print("Dictionary is empty")

    elif choice=="4":
        word=input("Enter the word to update meaning: ").lower()
        if word in dictionary:
            new_meaning=input("Enter the new meaning: ")
            dictionary[word]=new_meaning
            print("Meaning updated successfully!")
            print("Updated Meaning:", dictionary[word])
        else:
            print("Word not found in the dictionary")

    elif choice=="5":
        word=input("Enter a word to delete: ")
        if word in dictionary:
            deleted_meaning=dictionary.pop(word)
            print("Word deleted Successfuly!")
            print("Deleted Meaning:",deleted_meaning)
        else:
            print("word not found")

    elif choice=="6":
        print("Exiting the Program.........")
        break

    
    else:
        print("Invalid choice!!")


