import tkinter as tk
from tkinter import ttk, messagebox
import subprocess
import os
import json

class AppLauncher:
    def __init__(self, root):
        self.root = root
        self.config = self.load_config()
        
        self.root.title(self.config["window"]["title"])
        self.root.geometry(self.config["window"]["geometry"])
        self.root.resizable(False, True)
        self.min_height = 200
        
        # Центрируем окно на экране
        self.center_window()
        
        # Заголовок
        title_label = tk.Label(
            root, 
            text="Быстрый запуск приложений", 
            font=("Arial", 16, "bold"),
            pady=20
        )
        title_label.pack()
        
        # Создаем кнопки для каждого приложения из конфига
        self.button_frame = tk.Frame(self.root)
        self.button_frame.pack(pady=10, padx=20, fill=tk.X)
        self.create_app_buttons()
        
        # Кнопки управления
        buttons_frame = tk.Frame(self.root)
        buttons_frame.pack(pady=10)
        
        add_button = ttk.Button(
            buttons_frame,
            text="Добавить приложение",
            command=self.add_app_dialog
        )
        add_button.pack(side=tk.LEFT, padx=5)
        
        exit_button = ttk.Button(
            buttons_frame, 
            text="Выход", 
            command=self.root.quit
        )
        exit_button.pack(side=tk.LEFT, padx=5)
        
        self.update_window_height()
    
    def update_window_height(self):
        """Обновляет высоту окна в зависимости от количества приложений"""
        self.root.update_idletasks()
        
        if self.apps:
            base_height = 200 + len(self.apps) * 60
            current_geometry = self.root.geometry()
            width = int(current_geometry.split('x')[0])
            self.root.geometry(f'{width}x{base_height}')
        
        self.center_window()
    
    def load_config(self):
        """Загружает конфигурацию из JSON файла"""
        self.config_path = os.path.join(os.path.dirname(__file__), "config.json")
        
        default_config = {
            "window": {
                "title": "AppCore - Быстрый запуск приложений",
                "geometry": "500x350"
            },
            "apps": []
        }
        
        if not os.path.exists(self.config_path):
            return default_config
        
        try:
            with open(self.config_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return default_config
    
    @property
    def apps(self):
        """Возвращает список приложений из конфига"""
        return self.config["apps"]
    
    def save_config(self):
        """Сохраняет конфигурацию в JSON файл"""
        with open(self.config_path, "w", encoding="utf-8") as f:
            json.dump(self.config, f, indent=2, ensure_ascii=False)
    
    def center_window(self):
        """Центрирует окно на экране"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def create_app_buttons(self):
        """Создает кнопки для запуска приложений"""
        for widget in self.button_frame.winfo_children():
            widget.destroy()
        
        for app in self.apps:
            # Создаем фрейм для каждого приложения
            app_frame = tk.Frame(self.button_frame, pady=10)
            app_frame.pack(fill=tk.X)
            
            # Название и описание
            info_frame = tk.Frame(app_frame)
            info_frame.pack(side=tk.LEFT, padx=10)
            
            name_label = tk.Label(
                info_frame, 
                text=app["name"], 
                font=("Arial", 12, "bold")
            )
            name_label.pack(anchor=tk.W)
            
            desc_label = tk.Label(
                info_frame, 
                text=app["description"], 
                font=("Arial", 9),
                fg="gray"
            )
            desc_label.pack(anchor=tk.W)
            
            # Кнопка запуска
            launch_button = ttk.Button(
                app_frame,
                text="Запустить",
                command=lambda path=app["path"]: self.launch_app(path)
            )
            launch_button.pack(side=tk.RIGHT, padx=10)
            
            # Разделитель
            separator = ttk.Separator(self.button_frame, orient='horizontal')
            separator.pack(fill=tk.X, pady=5)
    
    def add_app_dialog(self):
        """Открывает диалог для добавления нового приложения"""
        dialog = tk.Toplevel(self.root)
        dialog.title("Добавить приложение")
        dialog.geometry("400x250")
        dialog.resizable(False, False)
        
        def select_folder():
            from tkinter import filedialog
            folder_path = filedialog.askdirectory()
            if folder_path:
                path_entry.delete(0, tk.END)
                path_entry.insert(0, folder_path)
        
        tk.Label(dialog, text="Название:").pack(pady=(20, 5))
        name_entry = tk.Entry(dialog, width=40)
        name_entry.pack()
        
        tk.Label(dialog, text="Путь к папке:").pack(pady=(10, 5))
        path_frame = tk.Frame(dialog)
        path_frame.pack()
        path_entry = tk.Entry(path_frame, width=30)
        path_entry.pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(path_frame, text="Обзор...", command=select_folder).pack(side=tk.LEFT)
        
        tk.Label(dialog, text="Описание:").pack(pady=(10, 5))
        desc_entry = tk.Entry(dialog, width=40)
        desc_entry.pack()
        
        def save_app():
            name = name_entry.get().strip()
            path = path_entry.get().strip()
            description = desc_entry.get().strip()
            
            if not name or not path:
                messagebox.showerror("Ошибка", "Название и путь обязательны!")
                return
            
            self.config["apps"].append({
                "name": name,
                "path": path,
                "description": description or "Без описания"
            })
            self.save_config()
            self.create_app_buttons()
            self.update_window_height()
            dialog.destroy()
        
        button_frame = tk.Frame(dialog)
        button_frame.pack(pady=20)
        ttk.Button(button_frame, text="Сохранить", command=save_app).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Отмена", command=dialog.destroy).pack(side=tk.LEFT, padx=5)
    
    def launch_app(self, app_path):
        """Запускает приложение: ищет run.bat, если нет - открывает папку"""
        try:
            # Проверяем существование папки
            if not os.path.exists(app_path):
                messagebox.showerror(
                    "Ошибка", 
                    f"Папка не найдена:\n{app_path}"
                )
                return
            
            # Ищем run.bat в папке
            run_bat_path = os.path.join(app_path, "run.bat")
            
            if os.path.exists(run_bat_path):
                # Запускаем run.bat с правильной рабочей директорией
                subprocess.Popen([run_bat_path], shell=True, cwd=app_path)
            else:
                # Если run.bat не найден, открываем папку в проводнике
                os.startfile(app_path)
        
        except Exception as e:
            messagebox.showerror(
                "Ошибка", 
                f"Не удалось запустить приложение:\n{str(e)}"
            )

def main():
    root = tk.Tk()
    app = AppLauncher(root)
    root.mainloop()

if __name__ == "__main__":
    main()
