import tkinter as tk
from tkinter import ttk, messagebox
import requests
import webbrowser

CAT_API_URL = "https://api.thecatapi.com/v1/images/search"
DOG_API_URL = "https://dog.ceo/api/breeds/image/random"

class PetImageApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Коты и собаки")
        self.root.geometry("400x200")
        self.root.resizable(False, False)

        self.create_widgets()

    def create_widgets(self):
        title_label = ttk.Label(
            self.root,
            text="Генератор случайных питомцев",
            font=("Arial", 14, "bold")
        )
        title_label.pack(pady=20)

        btn_frame = ttk.Frame(self.root)
        btn_frame.pack(pady=20)

        self.cat_button = ttk.Button(
            btn_frame,
            text="🐱 Получить кота",
            command=self.get_cat,
            width=20
        )
        self.cat_button.pack(side="left", padx=10)

        self.dog_button = ttk.Button(
            btn_frame,
            text="🐶 Получить собаку",
            command=self.get_dog,
            width=20
        )
        self.dog_button.pack(side="left", padx=10)

        self.status_var = tk.StringVar(value="Готов")
        self.status_label = ttk.Label(
            self.root,
            textvariable=self.status_var,
            font=("Arial", 9),
            foreground="gray"
        )
        self.status_label.pack(pady=10)

    def get_image_url(self, api_type):
        try:
            url = CAT_API_URL if api_type == "cat" else DOG_API_URL
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()

            if api_type == "cat":
                return data[0]["url"]
            else:
                return data["message"]

        except Exception:
            return None

    def get_cat(self):
        self.status_var.set("Загрузка...")
        self.root.update()
        
        image_url = self.get_image_url("cat")
        if image_url:
            webbrowser.open(image_url)
            self.status_var.set("Кот открыт в браузере!")
        else:
            self.status_var.set("Ошибка")
            messagebox.showerror("Ошибка", "Не удалось загрузить кота")

    def get_dog(self):
        self.status_var.set("Загрузка...")
        self.root.update()
        
        image_url = self.get_image_url("dog")
        if image_url:
            webbrowser.open(image_url)
            self.status_var.set("Собака открыта в браузере!")
        else:
            self.status_var.set("Ошибка")
            messagebox.showerror("Ошибка", "Не удалось загрузить собаку")

def main():
    root = tk.Tk()
    app = PetImageApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()