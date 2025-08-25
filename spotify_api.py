import base64
import requests

def get_access_token():
    # Step 1: Encode credentials
    url = "http://accounts.spotify.com/api/token"
    
    client_id = 'a30700ecbbf2493b8f3a352aaddb1d16b' # Should be in a resources file
    client_secret = 'b64523e7c9db406087014391c8feba2f' # Should be in a resources file

    cred_string = client_id + ':' + client_secret
    byte_cred = cred_string.encode("utf-8")

    b64_string = base64.b64encode(byte_cred).decode("utf-8")

    # Step 2: Request token
    headers = {
        "Authorization": 'Basic ' + b64_string
    }

    data = {"grant-type": "client_credentials"}

    # Step 3: Get token
    response = requests.post(url, headers=headers, data=data)
    if response.status_code == 200:
        data = response.json()
        return data['access_token']
    else:
        print("Ran into an error when fetching token")


#get_access_token(client_id, client_secret)

#======================================================================================
def search_song(title):
    """Search a song by title"""

    url = f"https://api.spotify.com/v1/search"

    params = {
        'q': title,
        'type': 'track',
        'limit': 1
    }

    headers = {
        "Authorization": f"Bearer {get_access_token()}"
    }

    response = requests.get(url, headers=headers, params=params)

    if response.status_code == 200:
        data = response.json()
        print(data['track']['items'][0]['artists'][0]['name'])
        print(data['tracks']['items'][0]['album']['name'])
        print(data['tracks']['items'][0]['album']['images'][0]['url'])
        print(data['tracks']['items'][0]['name'])

#=========================================================================
def search_artist(artist_name):
    url = f"https://api.spotify.com/v1/search"

    params = {
        'q': artist_name,
        'type': 'artist',
        'limit': 1
    }

    headers = {
        "Authorization": f"Bearer {get_access_token()}"
    }

    response = requests.get(url, headers=headers, params=params)

    if response.status_code == 200:
        artist = response.json()
        print(artist['id'])
        print(artist['name'])
        print(artist['genres'])
        print(artist['popularity'])
        return {
            "id": artist['id'],
            "name": artist['name'],
            "genres": artist['genres'],
            "popularity": artist['popularity'],
        }

def get_top_tracks(artist_id):
    url = f"https://api.spotify.com/v1/artists/{artist_id}/top-tracks"
    
    params = {
        'market': 'US',
        'limit': 10
    }

    headers = {
        'Authorization': f"Bearer {get_access_token()}"
    }

    response = requests.get(url, headers=headers, params=params)

    if response.status_code == 200:
        data = response.json()
        for track_name in data['tracks']:
            print(track_name['name'])
        return data['tracks']

if __name__ == '__main__':
    #search_song('Lose Yourself')
    #search_artist('Eminem')
    new_dict = search_artist('Eminem')
    print(get_top_tracks(new_dict[id]))