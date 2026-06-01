from tkinter import *
import requests


def get_weather():
    city = cityField.get()

    key = '4cd8ab8c47e61c91c213d49738eff94c'
    url = 'https://api.openweathermap.org/data/2.5/weather'

    params = {'APPID': key, 'q': city, 'units': 'metric'}

    try:
        result = requests.get(url, params=params)
        weather = result.json()

        info['text'] = f"{str(weather['name'])}: {int(weather['main']['temp'])}°C"
    except Exception:
        info['text'] = "Ошибка получения данных"


root = Tk()
root['bg'] = '#fafafa'
root.title('Погодное приложение')
root.geometry('300x250')
root.resizable(width=False, height=False)

frame_top = Frame(root, bg='#ffb700', bd=5)
frame_top.place(relx=0.15, rely=0.15, relwidth=0.7, relheight=0.25)

frame_bottom = Frame(root, bg='#ffb700', bd=5)
frame_bottom.place(relx=0.15, rely=0.55, relwidth=0.7, relheight=0.25)

cityField = Entry(frame_top, bg='white', font=30)
cityField.pack()

btn = Button(frame_top, text='Посмотреть погоду', command=get_weather)
btn.pack()

info = Label(frame_bottom, text='Погода в городе', bg='#ffb700', font=40)
info.pack()

root.mainloop()
