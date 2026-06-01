from tkinter import *
import requests


def get_places():
    city = cityField.get()
    if not city:
        info['text'] = "Введите название города"
        return

    info['text'] = "Поиск достопримечательностей..."
    root.update()

    try:
        geo_url = "https://nominatim.openstreetmap.org/search"
        geo_params = {'q': city, 'format': 'json', 'limit': 1}
        headers = {'User-Agent': 'HistoricalGuideApp/1.0'}

        geo_response = requests.get(geo_url, params=geo_params, headers=headers).json()

        if not geo_response:
            info['text'] = "Город не найден"
            return

        lat = geo_response[0]['lat']
        lon = geo_response[0]['lon']

        wiki_url = "https://wikipedia.org/w/api.php"

        wiki_params = {
            'action': 'query',
            'list': 'geosearch',
            'gscoord': f"{lat}|{lon}",
            'gsradius': 10000,
            'gslimit': 2,
            'format': 'json'
        }

        wiki_response = requests.get(wiki_url, params=wiki_params, headers=headers).json()
        places = wiki_response['query']['geosearch']

        if not places:
            info['text'] = f"В городе {city}\nинтересных мест не найдено."
            return

        result_text = f"Достопримечательности {city}:\n\n"
        for i, place in enumerate(places, 1):
            result_text += f"{i}. {place['title']}\n"

        info['text'] = result_text

    except Exception as e:
        info['text'] = "Ошибка сети или запроса"


root = Tk()
root['bg'] = '#e6f2ff'
root.title('Исторический гид по городам')
root.geometry('350x300')
root.resizable(width=False, height=False)

frame_top = Frame(root, bg='#0066cc', bd=5)
frame_top.place(relx=0.1, rely=0.1, relwidth=0.8, relheight=0.25)

cityField = Entry(frame_top, bg='white', font=24, justify='center')
cityField.pack(fill=X, pady=2)

btn = Button(frame_top, text='Найти памятные места', font=12, command=get_places, bg='#ffcc00')
btn.pack(fill=X, pady=2)

frame_bottom = Frame(root, bg='#ffffff', bd=3, relief=SUNKEN)
frame_bottom.place(relx=0.1, rely=0.4, relwidth=0.8, relheight=0.5)

info = Label(frame_bottom, text='Введите город и нажмите кнопку', bg='white', font=14, wraplength=250, justify=LEFT)
info.pack(expand=True, fill=BOTH)

root.mainloop()
