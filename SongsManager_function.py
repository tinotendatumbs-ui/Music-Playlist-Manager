#Check Song ID
def is_valid_song_id(song_id):
    if len(song_id) < 2:
        return False
    if song_id[0] != "S":
        return False
    for character in song_id[1:]:
        if character < "0" or character > "9":
            return False
    return True
               else:
                    break
    while True:
        title = input("Enter Song Title (e.g. Espresso): ").strip()
        if title == "":
            print("Title cannot be empty!")
        elif "," in title:
            print("Title cannot contain a comma!")
        else:
            break
    while True:
        artist = input("Enter Song Artist (e.g. Sabrina Carpenter): ").strip()
        if artist == "":
            print("Artist cannot be empty!")
        elif "," in artist:
            print("Artist cannot contain a comma!")
        else:
            break
    while True:
        genre = input("Enter Genre (e.g. Pop, K-Pop, Hip-Hop, Lo-fi): ").strip()
        if genre == "":
            print("Genre cannot be empty!")
        elif "," in genre:
            print("Genre cannot contain a comma!")
        else:
            break
    while True:
        playlist_id = input("Enter Playlist ID (e.g. P01, P02, P03): ").strip().upper()
        if playlist_id == "":
            print("Playlist ID cannot be empty!")
        elif is_valid_playlist_id(playlist_id) == False:
            print("Invalid Playlist ID! It must be P followed by numbers only (e.g. P01)")
        else:
            break
    full_song = [song_id,title,artist,genre,playlist_id]
    with open("songs.txt","a") as file:
        file.write(",".join(full_song) +"\n")
    with open("listening.txt","a") as file:
        file.write(song_id + ",0,0\n")
    print("Song Added Successfully")

#View Songs
def view_songs():
    print(f"{'Song ID':<9}{'Title':<24}{'Artist':<22}{'Genre':<11}{'Playlist':<8}")
    print("-"*74)
    with open("songs.txt","r") as file:
        for line in file:
            fields = line.strip().split(",")
            if len(fields) == 5:
                print(f"{fields[0]:<8} {fields[1][:23]:<24}{fields[2][:21]:<22}{fields[3][:10]:<11}{fields[4]:<8}")


#Update Song
def update_song():
    print("=UPDATE SONGS(+/-)=")
    while True:
        user_input = input("\nWould you like to update a song? Enter Y for yes or N for no: ").strip()
        print()
        if user_input.upper() == "Y":
            view_songs()
            while True:
                print()
                song_id = input("Enter the Song ID to update (e.g. S01) or 0 to cancel: ").strip().upper()
                if song_id == "0":
                    print("Update cancelled")
                    return
                elif song_id == "":
                    print("Song ID cannot be empty! Enter 0 to cancel")
                else:
                    break
            with open("songs.txt","r") as file:
                songs = file.readlines()
            song_found = False
            for i in range(len(songs)):
                fields = songs[i].strip().split(",")
                if len(fields) == 5 and fields[0].upper() == song_id:
                    print("\nSong Found!")
                    print("Current_title:", fields[1])
                    print("Current_artist:", fields[2])
                    print("Current_genre:", fields[3])
                    print("Current_playlist_Id:", fields[4])
                    while True:
                        new_title = input("Enter new title (e.g. Espresso) or press Enter to keep it: ").strip()
                        if "," in new_title:
                            print("Title cannot contain a comma!")
                        else:
                            break
                    if new_title != "":
                        fields[1] = new_title
                    while True:
                        new_artist = input("Enter new artist (e.g. Sabrina Carpenter) or press Enter to keep it: ").strip()
                        if "," in new_artist:
                            print("Artist cannot contain a comma!")
                        else:
                            break
                    if new_artist != "":
                        fields[2] = new_artist
                    while True:
                        new_genre = input("Enter new genre (e.g. Pop, K-Pop, Hip-Hop, Lo-fi) or press Enter to keep it: ").strip()
                        if "," in new_genre:
                            print("Genre cannot contain a comma!")
                        else:
                            break
                    if new_genre != "":
                        fields[3] = new_genre
                    while True:
                        new_playlist_id = input("Enter new Playlist ID (e.g. P01, P02, P03) or press Enter to keep it: ").strip().upper()
                        if new_playlist_id == "":
                            break
                        elif is_valid_playlist_id(new_playlist_id) == False:
                            print("Invalid Playlist ID! It must be P followed by numbers only (e.g. P01)")
                        else:
                            fields[4] = new_playlist_id
                            break
                    songs[i] = ",".join(fields) + "\n"
                    song_found = True
                    break
            if song_found:
                with open("songs.txt","w") as file:
                    for song in songs:
                        file.write(song)
                print("Update Successful!")
            else:
                print("Song not found!")
        elif user_input.upper() == "N":
            print("You have chosen to stop updating songs")
            break
        else:
            print("Invalid input! Please enter Y or N")

#Delete function
def delete_song():
    print("DELETE SONGS (-)")
    view_songs()
    print()
    while True:
        song_id = input("Enter the Song ID to delete (e.g. S01) or 0 to cancel: ").strip().upper()
        if song_id == "0":
            print("Delete cancelled")
            return
        elif song_id == "":
            print("Song ID cannot be empty! Enter 0 to cancel")
        else:
            break
    with open("songs.txt","r") as file:
        songs = file.readlines()
    song_found = False
    updated_list = []
    for i in songs:
        fields = i.strip().split(",")
        if fields[0].upper() == song_id:
            song_found = True
            print("Song found:", i.strip())
        else:
            updated_list.append(i)
    if song_found:
        while True:
            answer = input("Are you sure you want to delete this song? Enter Y for yes or N for no: ").strip().upper()
            if answer == "Y" or answer == "N":
                break
            print("Invalid input! Please enter Y or N")
        if answer == "N":
            print("Delete cancelled")
        else:
            with open("songs.txt","w") as file:
                for song in updated_list:
                    file.write(song)
            with open("listening.txt","r") as file:
                records = file.readlines()
            updated_records = []
            for record in records:
                fields = record.strip().split(",")
                if fields[0].upper() != song_id:
                    updated_records.append(record)
            with open("listening.txt","w") as file:
                for record in updated_records:
                    file.write(record)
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
#Check Playlist ID
def is_valid_playlist_id(playlist_id):
    if len(playlist_id) < 2:
        return False
    if playlist_id[0] != "P":
        return False
    for character in playlist_id[1:]:
        if character < "0" or character > "9":
            return False
    return True

#The add function
def add_songs():
    print("=ADD SONGS (+)=")
    while True:
        song_id = input("Enter Song ID (e.g. S01, S02, S03) or 0 to cancel: ").strip().upper()
        if song_id == "0":
            print("Add cancelled")
            return
        elif song_id == "":
            print("Song ID cannot be empty!")
        elif is_valid_song_id(song_id) == False:
            print("Invalid Song ID! It must be S followed by numbers only (e.g. S01)")
        else:
            with open("songs.txt","r") as file:
                songs = file.readlines()
                duplicate = False
                for song in songs:
                    fields = song.strip().split(",")
                    if fields[0].upper() == song_id:
                        duplicate = True
                        break
                if duplicate:
                    print("Song Already Exists")
                else:
                    break
    while True:
        title = input("Enter Song Title (e.g. Espresso): ").strip()
        if title == "":
            print("Title cannot be empty!")
        elif "," in title:
            print("Title cannot contain a comma!")
        else:
            break
    while True:
        artist = input("Enter Song Artist (e.g. Sabrina Carpenter): ").strip()
        if artist == "":
            print("Artist cannot be empty!")
        elif "," in artist:
            print("Artist cannot contain a comma!")
        else:
            break
    while True:
        genre = input("Enter Genre (e.g. Pop, K-Pop, Hip-Hop, Lo-fi): ").strip()
        if genre == "":
            print("Genre cannot be empty!")
        elif "," in genre:
            print("Genre cannot contain a comma!")
        else:
            break
    while True:
        playlist_id = input("Enter Playlist ID (e.g. P01, P02, P03): ").strip().upper()
        if playlist_id == "":
            print("Playlist ID cannot be empty!")
        elif is_valid_playlist_id(playlist_id) == False:
            print("Invalid Playlist ID! It must be P followed by numbers only (e.g. P01)")
        else:
            break
    full_song = [song_id,title,artist,genre,playlist_id]
    with open("songs.txt","a") as file:
        file.write(",".join(full_song) +"\n")
    with open("listening.txt","a") as file:
        file.write(song_id + ",0,0\n")
    print("Song Added Successfully")

#View Songs
def view_songs():
    print(f"{'Song ID':<9}{'Title':<24}{'Artist':<22}{'Genre':<11}{'Playlist':<8}")
    print("-"*74)
    with open("songs.txt","r") as file:
        for line in file:
            fields = line.strip().split(",")
            if len(fields) == 5:
                print(f"{fields[0]:<8} {fields[1][:23]:<24}{fields[2][:21]:<22}{fields[3][:10]:<11}{fields[4]:<8}")


#Update Song
def update_song():
    print("=UPDATE SONGS(+/-)=")
    while True:
        user_input = input("\nWould you like to update a song? Enter Y for yes or N for no: ").strip()
        print()
        if user_input.upper() == "Y":
            view_songs()
            while True:
                print()
                song_id = input("Enter the Song ID to update (e.g. S01) or 0 to cancel: ").strip().upper()
                if song_id == "0":
                    print("Update cancelled")
                    return
                elif song_id == "":
                    print("Song ID cannot be empty! Enter 0 to cancel")
                else:
                    break
            with open("songs.txt","r") as file:
                songs = file.readlines()
            song_found = False
            for i in range(len(songs)):
                fields = songs[i].strip().split(",")
                if len(fields) == 5 and fields[0].upper() == song_id:
                    print("\nSong Found!")
                    print("Current_title:", fields[1])
                    print("Current_artist:", fields[2])
                    print("Current_genre:", fields[3])
                    print("Current_playlist_Id:", fields[4])
                    while True:
                        new_title = input("Enter new title (e.g. Espresso) or press Enter to keep it: ").strip()
                        if "," in new_title:
                            print("Title cannot contain a comma!")
                        else:
                            break
                    if new_title != "":
                        fields[1] = new_title
                    while True:
                        new_artist = input("Enter new artist (e.g. Sabrina Carpenter) or press Enter to keep it: ").strip()
                        if "," in new_artist:
                            print("Artist cannot contain a comma!")
                        else:
                            break
                    if new_artist != "":
                        fields[2] = new_artist
                    while True:
                        new_genre = input("Enter new genre (e.g. Pop, K-Pop, Hip-Hop, Lo-fi) or press Enter to keep it: ").strip()
                        if "," in new_genre:
                            print("Genre cannot contain a comma!")
                        else:
                            break
                    if new_genre != "":
                        fields[3] = new_genre
                    while True:
                        new_playlist_id = input("Enter new Playlist ID (e.g. P01, P02, P03) or press Enter to keep it: ").strip().upper()
                        if new_playlist_id == "":
                            break
                        elif is_valid_playlist_id(new_playlist_id) == False:
                            print("Invalid Playlist ID! It must be P followed by numbers only (e.g. P01)")
                        else:
                            fields[4] = new_playlist_id
                            break
                    songs[i] = ",".join(fields) + "\n"
                    song_found = True
                    break
            if song_found:
                with open("songs.txt","w") as file:
                    for song in songs:
                        file.write(song)
                print("Update Successful!")
            else:
                print("Song not found!")
        elif user_input.upper() == "N":
            print("You have chosen to stop updating songs")
            break
        else:
            print("Invalid input! Please enter Y or N")

#Delete function
def delete_song():
    print("DELETE SONGS (-)")
    view_songs()
    print()
    while True:
        song_id = input("Enter the Song ID to delete (e.g. S01) or 0 to cancel: ").strip().upper()
        if song_id == "0":
            print("Delete cancelled")
            return
        elif song_id == "":
            print("Song ID cannot be empty! Enter 0 to cancel")
        else:
            break
    with open("songs.txt","r") as file:
        songs = file.readlines()
    song_found = False
    updated_list = []
    for i in songs:
        fields = i.strip().split(",")
        if fields[0].upper() == song_id:
            song_found = True
            print("Song found:", i.strip())
        else:
            updated_list.append(i)
    if song_found:
        while True:
            answer = input("Are you sure you want to delete this song? Enter Y for yes or N for no: ").strip().upper()
            if answer == "Y" or answer == "N":
                break
            print("Invalid input! Please enter Y or N")
        if answer == "N":
            print("Delete cancelled")
        else:
            with open("songs.txt","w") as file:
                for song in updated_list:
                    file.write(song)
            with open("listening.txt","r") as file:
                records = file.readlines()
            updated_records = []
            for record in records:
                fields = record.strip().split(",")
                if fields[0].upper() != song_id:
                    updated_records.append(record)
            with open("listening.txt","w") as file:
                for record in updated_records:
                    file.write(record)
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
