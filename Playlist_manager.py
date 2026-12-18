#program that allows users to create , manage and view playlists

#FUNCTION1: Main Menu
#allows user to select how they would like to manipulate the playlist
def playlist_main():
    while True:
        option = input("What would you like to do :\n1.Create playlist\n2.Add song\n3.Remove a song\n4.Update details\n5.Display playlists\n6.Exit\n")
        match option:
            case "1":
                create()
            case "2":
                add_song()
            case "3":
                remove_song()
            case "4":
                update_playlist()
            case "5":
                display_playlist()
            case "6":
                print("Thank you for using Playlist Manager!")
                break
            case _:
                print("Invalid input")
            

#========================================================================================================================================================

#reading Playlist.txt
def readfile():
#checking if the file exists , if no ERROR is displayed
    try:
        Playlist_file =r"C:\Users\Diana\Desktop\Playlist Manager\Playlist.txt"
        file = open(Playlist_file,'r')
        playlists = file.readlines()
        file.close()
        return playlists
    except FileNotFoundError:
         print("File was not found")
         return []

#======================================================================================================================================================                            


#FUNCTION2 : Create playlist
import datetime
def create():
#creation of a condition that allows iteration if a wrong user input is identified 
    proceed = input("Hello user would you like to create a new playlist [Y / N]?")
    #if user says no they will be directed to the main menu of the Playlist section
    if proceed.upper()=="N":
       print("You will now be redirected to the main menu")
    while proceed.upper()=="Y":
  
#prompting the user to enter the playlist name and genre      
        playlist_name=input("Enter a playlist name")
        genre=input("Enter the playlist genre")
  
#verification the input fields are not empty
        if (playlist_name == "") or (genre == ""):
            print("Fill in the playlist name and genre!")

#if verification is passed program now creates the rest of the information        
        else:
            playlists=readfile()
            playlistID = "P_0" + str(len(playlists) + 1)
#allowing the program to auto generate date created 
            date = str(datetime.date.today())
            file = open(r"C:\Users\Diana\Desktop\Playlist Manager\Playlist.txt",'a')
            file.write(playlistID +"|"+ playlist_name + "|" + genre + "|" + "|" + date + "\n")
            file.close()
            print(f"Wonderful, your playlist has been created!\nYour playlist ID is, {playlistID}\n")
            proceed=input("Would you like to create another playlist [Y/N]?")

#======================================================================================================================================================
            
#FUNCTION3:Add song
#allowing the user to select which playlist they would like to add songs to
def add_song():
#displaying available playlists
    playlists=readfile()
    print("=== Playlists ===\n")
    for line in playlists:
        if line.strip() != "":
            playlist_details = line.strip().split("|")
            print(f"{playlist_details[1]}")
    choice = input("Which playlist would you like to 'add song'?")
#checking if the playlist entered exists in the file
    exists = False
    for i in range (len(playlists)):
        if playlists[i].strip() != "":
            playlist_details=playlists[i].strip().split("|")
            if choice == playlist_details[1]:
                exists = True
                break
#reading and displaying Songs.txt
    if exists:
        file=open(r"C:\Users\Diana\Desktop\Playlist Manager\Songs.txt",'r')
        songs=file.readlines()
        file.close()
        print("\n=== Available songs ===\n")
        for line in songs:
            if line.strip() != "":
                song_details = line.strip().split(",")
                print(f"SongID: {song_details[0]}\nSongName: {song_details[1]}\n")
        song_choice = input("Which song would you like to add?").strip()
#checking if the song entered exixts in the file
        valid = False
        matched_song_id=""
        for x in range(len(songs)):
            if songs[x].strip() != "":
                song_details = songs[x].strip().split(",")
                if (song_choice == song_details[0]) or (song_choice == song_details[1]):
                    valid = True
                    matched_song_id = song_details[0].strip()
                    break
#if yes,checking if the song is not already in the playlist
        if valid:
            if matched_song_id in playlist_details[3].split(","):
                print("Song is already in playlist\n")
#adding song to desired playlist
            else:
                if playlist_details[3]=="":
                    playlist_details[3] = matched_song_id
                else:
                    playlist_details[3]=playlist_details[3] + "," + matched_song_id
#saving the song to the file
                playlists[i] = "|".join(playlist_details) + "\n"
                file = open(r"C:\Users\Diana\Desktop\Playlist Manager\Playlist.txt",'w')
                for line in playlists:
                    file.write(line)
                file.close()
                print("Song successfully added!\n")
                        
        else:
            print("Song does not exist")
                            
    else:
        print("Playlist does not exist")

#=========================================================================================================================================================

#FUNCTION4 : Remove Songs
def remove_song():
    playlists=readfile()
#displaying available playlists
    playlists=readfile()
    print("=== Playlists ===\n")
    for line in playlists:
        if line.strip() != "":
            playlist_details = line.strip().split("|")
            print(f"PlaylistID:{playlist_details[0]}\nPlaylistName:{playlist_details[1]}\n")    
    playlist_ID = input("Enter the id of the playlist you would like to manipulate:")
#checking if the playlist entered exists in the file
    exists = False
    for i in range (len(playlists)):
        if playlists[i].strip() != "":
            playlist_details=playlists[i].strip().split("|")
            if playlist_ID == playlist_details[0]:
                exists = True
                break
#displaying songs available in the play list 
    if exists:
        file=open(r"C:\Users\Diana\Desktop\Playlist Manager\Songs.txt",'r')
        songs=file.readlines()
        file.close()

        updated_lines=[]
        for line in playlists:
            if line.strip() != "":
                playlist_details = line.strip().split("|")
                if playlist_details[0] == playlist_ID:
                    print(f"== Songs in {playlist_details[1]} ==\n")
                    song_id = [s.strip() for s in playlist_details[3].split(",")]
                    for songs_line in songs:
                        if songs_line.strip() != "":
                            song_details = songs_line.strip().split(",")
                            if song_details[0].strip() in song_id:
                                print(f"Song_ID: {song_details[0]}\nSong_Name: {song_details[1]}\n")
                    discard = input("Which song would you like to remove?")
                    if discard in song_id:
                        song_id.remove(discard)
                        print("Song has been removed\n ")
                    else:
                        print("Song entered was not found\n")
                    playlist_details[3] = ",".join(song_id)
                    updated_line = "|".join(playlist_details) + "\n"
                    updated_lines.append(updated_line)
                else:
                    updated_lines.append(line)
                    
        file = open(r"C:\Users\Diana\Desktop\Playlist Manager\Playlist.txt",'w')
        file.writelines(updated_lines)
        file.close()
                     
    else:
        print("File does not exist\n")
#===========================================================================================================================================================


#FUNCTION5 : UpdateDetails
def update_playlist():
    playlists = readfile()
    print("=== Playlists ===\n")
    for line in playlists:
        if line.strip() != "":
            playlist_details = line.strip().split("|")
            print(f"PlaylistID:{playlist_details[0]}\nPlaylistName:{playlist_details[1]}\n")
    playlist_ID = input("Enter the ID of the playlist you would like to update?")
    exists = False
    for i in range (len(playlists)):
        if playlists[i].strip() != "":
            playlist_details=playlists[i].strip().split("|")
            if playlist_ID == playlist_details[0]:
                exists = True
                break
    if exists:
        change = input("What would you like to change in this playlist:\n1.Name\n2.Genre description")
        match change:
            case "1":
                new_name = input("Enter the new playlist name")
                playlist_details[1] = new_name
                print("Name successfully changed")

            case "2":
                new_genre = input("Enter the new genre for your playlist")
                playlist_details[2] = new_genre
                print("Genre successfully changed")
    
            case _ :
                print("Invalid input\n Please be sure to enter 1 or 2!")
            
        playlists[i] = "|".join(playlist_details) + "\n"
        file = open(r"C:\Users\Diana\Desktop\Playlist Manager\Playlist.txt",'w')
        file.writelines(playlists)
        file.close()
    else:
        print("Playlist does not exist")
            
#=======================================================================================================================================================

#FUNCTION6 : Display
def display_playlist():
    playlists = readfile()
    file = open(r"C:\Users\Diana\Desktop\Playlist Manager\Songs.txt",'r')
    songs = file.readlines()
    file.close()
    for line in playlists:
        if line.strip() != "":
            playlist_details = line.strip().split("|")
            print(f"== {playlist_details[1]} ==\n")
            print(f"Genre:{playlist_details[2]}")
            song_id = [s.strip() for s in playlist_details[3].split(",")]
            for songs_line in songs:
                if songs_line.strip() != "":
                    song_details = songs_line.strip().split(",")
                    if song_details[0].strip() in song_id:
                        print(f"Song_Name: {song_details[1]}\n")
    print("Playlists SUCCESSFULLY displayed!\n")

        

#=========================================================================================================================================================
playlist_main()
        
        
     #The end of Playlist_Manager!
                        #done by Diana Mutenga


         
