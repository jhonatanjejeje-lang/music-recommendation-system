import requests
import base64
import random
import csv

# ================================
# 🔑 AUTENTICACIÓN SPOTIFY API
# ================================
client_id = "707d8850cf45472c82251fccfc9aeefb"
client_secret = "b3007632f7c7414cab834d0d443f7d7d"

auth_string = f"{client_id}:{client_secret}"
b64_auth_string = base64.b64encode(auth_string.encode()).decode()

url_token = "https://accounts.spotify.com/api/token"
headers_token = {"Authorization": f"Basic {b64_auth_string}"}
data_token = {"grant_type": "client_credentials"}

response = requests.post(url_token, headers=headers_token, data=data_token)
access_token = response.json()["access_token"]

headers = {"Authorization": f"Bearer {access_token}"}
tracks = []

# ================================
# 🎵 GÉNEROS Y RECOLECCIÓN DE CANCIONES
# ================================
generos = ["rock", "pop", "clasica", "reggae", "salsa", "vallenato"]
limite_por_genero = 40

for genero in generos:
    url_search = f"https://api.spotify.com/v1/search?q={genero}&type=track&limit={limite_por_genero}"
    response = requests.get(url_search, headers=headers)
    data = response.json()

    for item in data["tracks"]["items"]:
        imagen = item["album"]["images"][0]["url"] if item["album"]["images"] else None
        url_spotify = item["external_urls"]["spotify"]
        track_info = {
            "nombre": item["name"],
            "artista": item["artists"][0]["name"],
            "album": item["album"]["name"],
            "genero": genero,
            "id_spotify": item["id"],
            "imagen": imagen,
            "url_spotify": url_spotify,
        }
        tracks.append(track_info)

# ================================
# 👥 GENERACIÓN DE USUARIOS Y CALIFICACIONES
# ================================
num_usuarios = 3000
usuarios = []
track_genero = [t["genero"] for t in tracks]

for user_id in range(1, num_usuarios + 1):
    edad = random.randint(15, 60)
    genero_usuario = random.choice(["M", "F"])
    region = random.choice(["Caribe", "Llanos", "Bogotá", "Santander"])
    genero_fav = random.choice(generos)
    clase_usuario = f"Amante del {genero_fav.capitalize()}"

    calificaciones = []
    for g in track_genero:
        if g == genero_fav:
            calificaciones.append(random.choices([3, 4, 5], weights=[1, 3, 6])[0])
        else:
            calificaciones.append(random.choices([0, 1, 2, 3, 4], weights=[3, 3, 2, 1, 1])[0])

    usuario = [user_id, edad, genero_usuario, region, genero_fav.capitalize(), clase_usuario] + calificaciones
    usuarios.append(usuario)

# ================================
# ⚠️ AÑADIR RUIDO (30% USUARIOS CAMBIADOS)
# ================================
random.shuffle(usuarios)
porcentaje_ruido = 0.3
num_ruido = int(num_usuarios * porcentaje_ruido)

for i in range(num_ruido):
    actual_genero = usuarios[i][4]
    posibles_generos = [g.capitalize() for g in generos if g.capitalize() != actual_genero]
    nuevo_genero = random.choice(posibles_generos)
    usuarios[i][4] = nuevo_genero
    usuarios[i][5] = f"Amante del {nuevo_genero}"

print(f"⚙️ Se modificaron {num_ruido} usuarios ({porcentaje_ruido*100:.0f}%) para añadir ruido.\n")

# ================================
# 💾 GUARDAR CSVs
# ================================
header = ["UserID", "Edad", "Genero", "Region", "GeneroFav", "ClaseUsuario"] + [t["nombre"] for t in tracks]

with open("dataset_canciones_spotify.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(header)
    writer.writerows(usuarios)

with open("info_canciones_spotify.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Nombre", "Artista", "Álbum", "Género", "SpotifyID", "Imagen", "URL_Spotify"])
    for t in tracks:
        writer.writerow([t["nombre"], t["artista"], t["album"], t["genero"], t["id_spotify"], t["imagen"], t["url_spotify"]])

print("✅ Dataset generado con ruido controlado (70% limpio, 30% modificado)")
print("✅ Archivos guardados: dataset_canciones_spotify.csv y info_canciones_spotify.csv")
