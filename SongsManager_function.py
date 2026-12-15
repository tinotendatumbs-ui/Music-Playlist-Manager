#The add function
def add_songs():
    print("=ADD SONGS (+)=")
    while True:
        song_id = input("Enter Song ID:")
        if song_id.strip() == "":
            print("Song ID cannot be empty!")
        else:
            with open("C:/Users/ADMIN/OneDrive/Desktop/MUSIC PLAYLIST MANAGER/songs.txt","r") as file:
                songs = file.readlines()
                duplicate = False
                for song in songs:
                    fields = song.strip().split(",")
                    if fields[0] == song_id:
                        duplicate = True
                        break
                if duplicate:
                    print("Song Already Exists")
                else:
                    break
    while True:
        title = input("Enter Song Title:")
        if title == "":
            print("Title cannot be empty!")
        else:
            break
    while True:
        artist = input("Enter Song Artist:")
        if artist == "":
            print("Title cannot be empty!")
        else:
            break
    while True:
        genre = input("Enter Genre:")
        if genre == "":
            print("Genre cannot be empty!")
        else:
            break
    while True:
        playlist_id = input("Enter Playlist_ID:")
        if not playlist_id.startswith("P"):
            print("Incorrect Input! Playlist ID must start with P")
        else:
            break
    full_song = [song_id,title,artist,genre,playlist_id]
    with open("C:/Users/ADMIN/OneDrive/Desktop/MUSIC PLAYLIST MANAGER/songs.txt","a") as file:
        file.write(",".join(full_song) +"\n")
        print("Song Added Sucessfully")
#View Songs
def view_songs():
    print(f"{'Song ID':<10} {'Titlte':<20} {'Artist':<30} {'Genre':<15} {'Playlist ID':<10}")
    print("-"*100)
    with open("C:/Users/ADMIN/OneDrive/Desktop/MUSIC PLAYLIST MANAGER/songs.txt","r") as file:
        for line in file:
            if line.strip() != "":
                fields = line.strip().split(",")
                print(f"{fields[0]:<10}{fields[1]:<20}{fields[2]:<30}{fields[3]:<25}{fields[4]:<20}")


#Update Song
def update_song():
    print("=UPDATE SONGS(+/-)=")
    while True:
        user_input = input("\nWould you like to update another song [Y/N]:")
        print()
        if user_input.upper() == "Y":
            view_songs()
            while True:
                print()
                song_id = input("Enter Song ID: ")
                if song_id.strip() == "":
                    print("Song ID cannot be empty!")
                else:
                    break
            with open("C:/Users/ADMIN/OneDrive/Desktop/MUSIC PLAYLIST MANAGER/songs.txt","r") as file:
                songs = file.readlines()
                song_found = False
                for i in range(len(songs)):
                    fields = songs[i].strip().split(",")
                    if fields[0] == song_id:
                        print("\nSong Found!")
                        print("Current_title:", fields[1])
                        print("Current_artist:", fields[2])
                        print("Current_genre:", fields[3])
                        print("Current_playlist_Id:", fields[4])
                        new_title = input("Enter new title or Press Enter to keep record:")
                        if new_title != "":
                            fields[1] = new_title
                        new_artist = input("Enter New Song Artist or Press Enter to keep record:")
                        if new_artist != "":
                            fields[2] = new_artist
                        new_genre = input("Enter New Song Genre or Press Enter to keep record:")
                        if new_genre != "":
                            fields[3] = new_genre
                        new_playlist_id = input("Enter New Song Playlist ID or Press Enter to keep record:")
                        if  new_playlist_id != "":
                            if new_playlist_id.startswith("P"):
                                fields[4] =  new_playlist_id
                            else:
                                print("Playlist Id must start with P")
                        songs[i] = ",".join(fields) + "\n"
                        song_found = True
                        break
                if song_found:
                    with open("C:/Users/ADMIN/OneDrive/Desktop/MUSIC PLAYLIST MANAGER/songs.txt","w") as file:
                        file.writelines(songs)
                        print("Update Successful!")
                else:
                    print("Song not found!")
        elif user_input.upper() == "N":
            print("You have chosen to stop updating songs")
            break
        else:
            print("Invalid input!")

#Delete function
def delete_song():
    print("DELETE SONGS (-)")
    view_songs()
    print()
    while True:
        song_id = input("Enter Song_ID: ")
        if song_id.strip() == "":
            print("Song Id cannot be empty!")
        else:
            break
    with open("C:/Users/ADMIN/OneDrive/Desktop/MUSIC PLAYLIST MANAGER/songs.txt","r") as file:
        songs = file.readlines()
        song_found = False
        updated_list = []
        for i in songs:
            fields = i.strip().split(",")
            if fields[0] == song_id:
                song_found = True
                print("Song found, Removing record...")
            else:
                updated_list.append(i)
        if song_found:
            with open("C:/Users/ADMIN/OneDrive/Desktop/MUSIC PLAYLIST MANAGER/songs.txt","w") as file:
                file.writelines(updated_list)
                print("Update was successful, Song Removed")
        else:
            print("Song Not Found!")
                

#Song Menu
def songs_menu():
    while True:
        try:
            print("==WELCOME TO SONGS MANAGER==")
            print("1. Add Songs")
            print("2. Update Songs")
            print("3. Delete Songs")
            print("4. Exit")
            print()
            choice = int(input("Enter Choice between 1 to 4:"))
            if choice == 1:
                print()
                add_songs()
            elif choice == 2:
                print()
                update_song()
            elif choice == 3:
                print()
                delete_song()
            elif choice == 4:
                print("ThankYou for using songs manager")
                break
            else:
                print("Invalid Input! Menu only accepts 1,2,3,4")
        except ValueError:
            print("Error:Invalid Input, please enter a number between 1 to 4")
songs_menu()
            
            

        
