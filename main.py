import tkinter as tk
from tkinter import messagebox, ttk
import requests
import json
import webbrowser
from PIL import Image, ImageTk
import io

class GitHubUserFinder:
    def __init__(self, root):
        # ... (создание интерфейса)
        self.load_favorites()

    def search_user(self):
        username = self.entry.get().strip()
        if not username:
            messagebox.showwarning("Ошибка", "Поле поиска не должно быть пустым")
            return
        url = f"https://api.github.com/users/{username}"
        response = requests.get(url)
        if response.status_code == 200:
            user_data = response.json()
            self.show_user_info(user_data)
        elif response.status_code == 404:
            messagebox.showerror("Ошибка", "Пользователь не найден")
        else:
            messagebox.showerror("Ошибка", f"Код ошибки: {response.status_code}")

    def show_user_info(self, data):
        # ... (отображение информации)
        pass

    def add_to_favorites(self):
        # ... (добавление в избранное)
        pass

    def save_favorites(self):
        with open('favorites.json', 'w') as f:
            json.dump(self.favorites, f)

    def load_favorites(self):
        try:
            with open('favorites.json', 'r') as f:
                self.favorites = json.load(f)
        except FileNotFoundError:
            self.favorites = []

if __name__ == "__main__":
    root = tk.Tk()
    app = GitHubUserFinder(root)
    root.mainloop()
