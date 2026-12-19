import SongsManager_function
import playlist_manager
import listening_activity
import reports


#Create data files
def create_data_files():
    data_files = ['songs.txt', 'playlists.txt', 'listening.txt']
    for file_name in data_files:
        data_file = open(file_name, 'a')
        data_file.close()


#Show menu
def show_menu():
    print()
    print('=' * 40)
    print('        MUSIC PLAYLIST MANAGER')
    print('=' * 40)
    print(' 1. Add a new song')
    print(' 2. Update song details')
    print(' 3. Delete a song')
    print(' 4. View all songs')
    print(' 5. Create a new playlist')
    print(' 6. Display a playlist')
    print(' 7. Log listening activity')
    print(' 8. Generate listening summary')
    print(' 9. Export summary to file')
    print(' 0. Exit')
    print('=' * 40)


#Main program
def main():
    create_data_files()
    print('Welcome to the Music Playlist Manager!')

    running = True
    while running:
        show_menu()
        choice = input('Enter your choice (0-9), e.g. 1 to add a song: ').strip()

        match choice:
            case '1':
                SongsManager_function.add_songs()
            case '2':
                SongsManager_function.update_song()
            case '3':
                SongsManager_function.delete_song()
            case '4':
                SongsManager_function.view_songs()
            case '5':
                playlist_manager.create_playlist()
            case '6':
                playlist_manager.display_playlist()
            case '7':
                listening_activity.log_listening()
            case '8':
                reports.show_summary()
            case '9':
                reports.export_summary()
            case '0':
                running = False
            case _:
                print('Invalid choice. Please enter a number from 0 to 9.')

        if running:
            input('\nPress Enter to go back to the menu...')

    print('Thank you for using the Music Playlist Manager. Goodbye!')


#Start program
main()
