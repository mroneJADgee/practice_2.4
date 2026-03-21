import os
import json
import requests
import tkinter as tk
from tkinter import ttk, messagebox
import webbrowser

CONFIG_FILE = "weather_config.json"

class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Погодное приложение")
        self.root.geometry("500x650")
        self.root.resizable(False, False)

        self.api_key = self.load_api_key()
        self.base_url = "https://api.openweathermap.org/data/2.5/weather"
        self.icon_url = "https://openweathermap.org/img/wn/{}@2x.png"

        self.city_var = tk.StringVar()
        self.temp_var = tk.StringVar(value="--")
        self.feels_like_var = tk.StringVar(value="--")
        self.humidity_var = tk.StringVar(value="--")
        self.pressure_var = tk.StringVar(value="--")
        self.wind_var = tk.StringVar(value="--")
        self.description_var = tk.StringVar(value="--")
        self.status_var = tk.StringVar(value="Готов к работе")

        self.create_widgets()

        self.load_last_city()

    def create_widgets(self):
        input_frame = ttk.LabelFrame(self.root, text="Город", padding=10)
        input_frame.pack(fill="x", padx=10, pady=5)

        ttk.Label(input_frame, text="Название города:").pack(anchor="w")
        city_entry = ttk.Entry(input_frame, textvariable=self.city_var, width=40)
        city_entry.pack(fill="x", pady=5)
        city_entry.bind("<Return>", lambda e: self.get_weather())

        btn_frame = ttk.Frame(input_frame)
        btn_frame.pack(fill="x", pady=5)

        ttk.Button(btn_frame, text="Получить погоду", command=self.get_weather).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Настройки API", command=self.open_settings).pack(side="left", padx=5)

        weather_frame = ttk.LabelFrame(self.root, text="Текущая погода", padding=10)
        weather_frame.pack(fill="both", expand=True, padx=10, pady=5)

        icon_frame = ttk.Frame(weather_frame)
        icon_frame.pack(pady=10)

        self.icon_label = ttk.Label(icon_frame, text="🌡️", font=("Segoe UI Emoji", 48))
        self.icon_label.pack()

        ttk.Label(icon_frame, textvariable=self.description_var, font=("Arial", 12)).pack()

        temp_frame = ttk.Frame(weather_frame)
        temp_frame.pack(pady=10)

        self.temp_label = ttk.Label(temp_frame, textvariable=self.temp_var, font=("Arial", 48, "bold"))
        self.temp_label.pack(side="left")

        ttk.Label(temp_frame, text="°C", font=("Arial", 24)).pack(side="left", anchor="n")

        ttk.Label(weather_frame, text="Ощущается как:", font=("Arial", 10)).pack()
        ttk.Label(weather_frame, textvariable=self.feels_like_var, font=("Arial", 12)).pack()

        details_frame = ttk.Frame(weather_frame)
        details_frame.pack(fill="x", pady=10)

        ttk.Label(details_frame, text="💧 Влажность:").grid(row=0, column=0, sticky="w", padx=10, pady=2)
        ttk.Label(details_frame, textvariable=self.humidity_var).grid(row=0, column=1, sticky="w", padx=10, pady=2)

        ttk.Label(details_frame, text="🌡️ Давление:").grid(row=1, column=0, sticky="w", padx=10, pady=2)
        ttk.Label(details_frame, textvariable=self.pressure_var).grid(row=1, column=1, sticky="w", padx=10, pady=2)

        ttk.Label(details_frame, text="💨 Ветер:").grid(row=2, column=0, sticky="w", padx=10, pady=2)
        ttk.Label(details_frame, textvariable=self.wind_var).grid(row=2, column=1, sticky="w", padx=10, pady=2)

        details_frame.columnconfigure(0, weight=1)
        details_frame.columnconfigure(1, weight=1)

        self.status_bar = ttk.Label(self.root, textvariable=self.status_var, relief="sunken", anchor="w")
        self.status_bar.pack(side="bottom", fill="x")

    def load_api_key(self):
        if os.path.exists(CONFIG_FILE):
            try:
                with open(CONFIG_FILE, "r", encoding='utf-8') as f:
                    config = json.load(f)
                    return config.get("api_key", "")
            except:
                return ""
        return ""

    def save_api_key(self, api_key):
        with open(CONFIG_FILE, "w", encoding='utf-8') as f:
            json.dump({"api_key": api_key}, f, ensure_ascii=False, indent=2)

    def load_last_city(self):
        if os.path.exists(CONFIG_FILE):
            try:
                with open(CONFIG_FILE, "r", encoding='utf-8') as f:
                    config = json.load(f)
                    last_city = config.get("last_city", "")
                    if last_city:
                        self.city_var.set(last_city)
            except:
                pass

    def save_last_city(self, city):
        config = {}
        if os.path.exists(CONFIG_FILE):
            try:
                with open(CONFIG_FILE, "r", encoding='utf-8') as f:
                    config = json.load(f)
            except:
                pass
        config["last_city"] = city
        with open(CONFIG_FILE, "w", encoding='utf-8') as f:
            json.dump(config, f, ensure_ascii=False, indent=2)

    def open_settings(self):
        settings_win = tk.Toplevel(self.root)
        settings_win.title("Настройки API")
        settings_win.geometry("450x180")
        settings_win.resizable(False, False)
        settings_win.grab_set()

        ttk.Label(settings_win, text="API ключ OpenWeatherMap:").pack(pady=(20, 5))
        
        api_entry = ttk.Entry(settings_win, width=55)
        api_entry.pack(pady=5)
        api_entry.insert(0, self.api_key)

        info_text = "Получить ключ можно на openweathermap.org (бесплатно)"
        ttk.Label(settings_win, text=info_text, font=("Arial", 8), foreground="gray").pack()

        def save_settings():
            new_key = api_entry.get().strip()
            if new_key:
                self.api_key = new_key
                self.save_api_key(new_key)
                messagebox.showinfo("Успех", "API ключ сохранён")
                settings_win.destroy()
            else:
                messagebox.showwarning("Предупреждение", "API ключ не может быть пустым")

        def show_api_info():
            webbrowser.open("https://openweathermap.org/api")

        btn_frame = ttk.Frame(settings_win)
        btn_frame.pack(pady=15)
        
        ttk.Button(btn_frame, text="Сохранить", command=save_settings).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Где получить ключ?", command=show_api_info).pack(side="left", padx=5)

    def get_weather_icon_emoji(self, icon_code):
        icon_map = {
            "01d": "☀️",  # ясно (день)
            "01n": "🌙",  # ясно (ночь)
            "02d": "⛅",  # малооблачно (день)
            "02n": "☁️",  # малооблачно (ночь)
            "03d": "☁️",  # облачно
            "03n": "☁️",
            "04d": "☁️",  # пасмурно
            "04n": "☁️",
            "09d": "🌧️",  # дождь
            "09n": "🌧️",
            "10d": "🌦️",  # ливень
            "10n": "🌧️",
            "11d": "⛈️",  # гроза
            "11n": "⛈️",
            "13d": "❄️",  # снег
            "13n": "❄️",
            "50d": "🌫️",  # туман
            "50n": "🌫️"
        }
        return icon_map.get(icon_code, "🌡️")

    def get_weather(self):
        city = self.city_var.get().strip()
        if not city:
            messagebox.showwarning("Предупреждение", "Введите название города")
            return

        if not self.api_key:
            messagebox.showwarning("Предупреждение", "Сначала укажите API ключ в настройках")
            self.open_settings()
            return

        self.status_var.set(f"Загрузка погоды для {city}...")
        self.root.update()

        params = {
            "q": city,
            "appid": self.api_key,
            "units": "metric",
            "lang": "ru"      
        }

        try:
            response = requests.get(self.base_url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()

            self.save_last_city(city)

            self.update_weather_display(data)
            self.status_var.set(f"Погода для {city} обновлена")
        except requests.exceptions.RequestException as e:
            self.status_var.set("Ошибка сети")
            error_msg = str(e)
            if "401" in error_msg:
                messagebox.showerror("Ошибка", "Неверный API ключ. Проверьте настройки.")
                self.open_settings()
            elif "404" in error_msg:
                messagebox.showerror("Ошибка", f"Город '{city}' не найден")
            else:
                messagebox.showerror("Ошибка", f"Не удалось получить погоду: {e}")
        except Exception as e:
            self.status_var.set("Ошибка")
            messagebox.showerror("Ошибка", str(e))

    def update_weather_display(self, data):
        temp = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        pressure = data["main"]["pressure"]
        wind_speed = data["wind"]["speed"]
        description = data["weather"][0]["description"].capitalize()
        icon_code = data["weather"][0]["icon"]

        self.temp_var.set(f"{temp:.1f}")
        self.feels_like_var.set(f"{feels_like:.1f}°C")
        self.humidity_var.set(f"{humidity}%")
        self.pressure_var.set(f"{pressure} гПа")
        self.wind_var.set(f"{wind_speed:.1f} м/с")
        self.description_var.set(description)
        
        weather_emoji = self.get_weather_icon_emoji(icon_code)
        self.icon_label.configure(text=weather_emoji, font=("Segoe UI Emoji", 64))

def main():
    root = tk.Tk()
    app = WeatherApp(root)
    
    def on_closing():
        root.destroy()
    
    root.protocol("WM_DELETE_WINDOW", on_closing)
    root.mainloop()

if __name__ == "__main__":
    main()