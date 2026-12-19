#Read data file
def read_file(file_name, number_of_fields):
    records = []

    try:
        data_file = open(file_name, 'r')
        lines = data_file.readlines()
        data_file.close()
    except FileNotFoundError:
        print('Warning:', file_name, 'was not found.')
        return records

    for line in lines:
        line = line.strip()
        if line == '':
            continue

        fields = line.split(',')
        if len(fields) != number_of_fields:
            print('Warning: skipped an invalid line in', file_name, '->', line)
            continue

        for i in range(len(fields)):
            fields[i] = fields[i].strip()

        records.append(fields)

    return records


#Get plays and rating
def get_plays_and_rating(song_id, listening):
    for record in listening:
        if record[0].upper() == song_id.upper():
            try:
                play_count = int(record[1])
                rating = int(record[2])
            except ValueError:
                print('Warning: invalid numbers in listening.txt for song', song_id)
                return [0, 0]

            if play_count < 0 or rating < 0 or rating > 5:
                print('Warning: out-of-range numbers in listening.txt for song', song_id)
                return [0, 0]

            return [play_count, rating]

    return [0, 0]


#Make summary
def make_summary():
    songs = read_file('songs.txt', 5)
    playlists = read_file('playlists.txt', 3)
    listening = read_file('listening.txt', 3)

    song_data = []
    for song in songs:
        plays_and_rating = get_plays_and_rating(song[0], listening)
        song_data.append([song[1], song[2], song[3], song[4],
                          plays_and_rating[0], plays_and_rating[1]])

    lines = []
    lines.append('=' * 60)
    lines.append('        MUSIC PLAYLIST MANAGER - LISTENING SUMMARY')
    lines.append('=' * 60)

    total_plays = 0
    rating_total = 0
    rated_songs = 0
    for song in song_data:
        total_plays += song[4]
        if song[5] > 0:
            rating_total += song[5]
            rated_songs += 1

    #Overview
    lines.append('')
    lines.append('1. OVERVIEW')
    lines.append('-' * 60)
    lines.append(f'Total songs available   : {len(song_data)}')
    lines.append(f'Total playlists created : {len(playlists)}')
    lines.append(f'Total plays logged      : {total_plays}')
    if rated_songs > 0:
        average_rating = rating_total / rated_songs
        lines.append(f'Average song rating     : {average_rating:.2f} out of 5')
    else:
        lines.append('Average song rating     : no songs rated yet')

    #Songs per playlist
    lines.append('')
    lines.append('2. SONGS PER PLAYLIST')
    lines.append('-' * 60)

    if len(playlists) == 0:
        lines.append('No playlists have been created yet.')
    else:
        lines.append(f"{'ID':<6}{'Playlist Name':<25}{'Mood':<14}{'Songs':>7}{'Plays':>8}")
        for playlist in playlists:
            song_count = 0
            play_count = 0
            for song in song_data:
                if song[3].upper() == playlist[0].upper():
                    song_count += 1
                    play_count += song[4]
            lines.append(f'{playlist[0]:<6}{playlist[1][:24]:<25}{playlist[2][:13]:<14}'
                         f'{song_count:>7}{play_count:>8}')

        no_playlist = 0
        for song in song_data:
            found = False
            for playlist in playlists:
                if song[3].upper() == playlist[0].upper():
                    found = True
            if found == False:
                no_playlist += 1
        if no_playlist > 0:
            lines.append(f'Note: {no_playlist} song(s) have a playlist ID that does not exist.')

    #Most-played song
    lines.append('')
    lines.append('3. MOST-PLAYED SONG')
    lines.append('-' * 60)

    highest_plays = 0
    if len(song_data) > 0:
        highest_plays = song_data[0][4]
    for song in song_data:
        if song[4] > highest_plays:
            highest_plays = song[4]

    if highest_plays == 0:
        lines.append('No plays have been logged yet.')
    else:
        for song in song_data:
            if song[4] == highest_plays:
                lines.append(f'{song[0]} by {song[1]} ({highest_plays} plays)')

        ranking = []
        for song in song_data:
            if song[4] > 0:
                ranking.append([song[4], song[0], song[1]])
        ranking.sort()
        ranking.reverse()

        lines.append('')
        lines.append('Top 5 songs:')
        lines.append(f"{'No.':<5}{'Title':<28}{'Artist':<20}{'Plays':>7}")
        for i in range(5):
            if i < len(ranking):
                lines.append(f'{i + 1:<5}{ranking[i][1][:27]:<28}{ranking[i][2][:19]:<20}'
                             f'{ranking[i][0]:>7}')

    #Top genre
    lines.append('')
    lines.append('4. GENRE WITH THE MOST PLAYS')
    lines.append('-' * 60)

    genre_names = []
    genre_plays = []
    for song in song_data:
        found = False
        for i in range(len(genre_names)):
            if genre_names[i].upper() == song[2].upper():
                genre_plays[i] += song[4]
                found = True
        if found == False:
            genre_names.append(song[2])
            genre_plays.append(song[4])

    highest_genre_plays = 0
    if len(genre_plays) > 0:
        highest_genre_plays = genre_plays[0]
    for plays in genre_plays:
        if plays > highest_genre_plays:
            highest_genre_plays = plays

    if highest_genre_plays == 0:
        lines.append('No plays have been logged yet.')
    else:
        for i in range(len(genre_names)):
            if genre_plays[i] == highest_genre_plays:
                lines.append(f'{genre_names[i]} ({highest_genre_plays} plays)')

        lines.append('')
        lines.append(f"{'Genre':<20}{'Plays':>7}")
        for i in range(len(genre_names)):
            lines.append(f'{genre_names[i][:19]:<20}{genre_plays[i]:>7}')

    lines.append('=' * 60)
    lines.append('                     END OF SUMMARY')
    lines.append('=' * 60)
    return lines


#Show summary
def show_summary():
    summary = make_summary()
    print()
    for line in summary:
        print(line)


#Export summary
def export_summary():
    bad_characters = '\\/:*?"<>|'

    while True:
        file_name = input('Enter file name (e.g. my_summary.txt), press Enter for summary.txt, or 0 to cancel: ').strip()

        if file_name == '0':
            print('Export cancelled.')
            return
        if file_name == '':
            file_name = 'summary.txt'
        if file_name[-4:].lower() != '.txt':
            file_name = file_name + '.txt'

        has_bad_character = False
        for character in file_name:
            if character in bad_characters:
                has_bad_character = True
        if has_bad_character:
            print('Error: the file name cannot contain', bad_characters)
            continue

        name = file_name.lower()
        if name == 'songs.txt' or name == 'playlists.txt' or name == 'listening.txt':
            print('Error: that is a data file of this system. Choose another name.')
            continue

        try:
            old_file = open(file_name, 'r')
            old_file.close()
            answer = input(file_name + ' already exists. Replace it? Enter Y for yes or N for no: ').strip().upper()
            if answer != 'Y':
                continue
        except FileNotFoundError:
            print('Creating new file', file_name)

        break

    summary = make_summary()
    summary_file = open(file_name, 'w')
    for line in summary:
        summary_file.write(line + '\n')
    summary_file.close()
    print('Summary saved to', file_name)
