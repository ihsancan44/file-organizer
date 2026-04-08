import customtkinter as ctk
from tkinter import filedialog, messagebox
import os
import shutil

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

class KilicOrganizer(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Kilic File Organizer")
        self.geometry("600x450")
        
         
        self.accent_color = "#32cd32"
        self.frame_color = "#24314f"
        self.configure(fg_color="#1a253a")

        # uygulama ikonum
        try:
            if os.path.exists("sword.ico"):
                self.after(200, lambda: self.iconbitmap("sword.ico"))
        except: pass

        
        self.label = ctk.CTkLabel(self, text="⚔️ KILIC FILE ORGANIZER", font=("Segoe UI", 26, "bold"), text_color=self.accent_color)
        self.label.pack(pady=30)

        # açıklama
        self.desc = ctk.CTkLabel(self, text="Select a messy folder and let the kilic organize it!", font=("Segoe UI", 14))
        self.desc.pack(pady=10)

        # klasör seçme butonumuz
        self.select_btn = ctk.CTkButton(self, text="SELECT FOLDER", font=("Segoe UI", 14, "bold"), height=45, command=self.select_folder)
        self.select_btn.pack(pady=20)

        # seçilen yol göstergesi
        self.path_label = ctk.CTkLabel(self, text="No folder selected", text_color="gray")
        self.path_label.pack(pady=5)

        # organize butonumuz 
        self.run_btn = ctk.CTkButton(self, text="START ORGANIZING", fg_color=self.accent_color, text_color="black", 
                                     font=("Segoe UI", 14, "bold"), height=45, command=self.organize_files)
        self.run_btn.pack(pady=20)

        self.target_path = ""

    def select_folder(self):
        self.target_path = filedialog.askdirectory()
        if self.target_path:
            self.path_label.configure(text=f"Selected: {self.target_path}", text_color="white")

    def organize_files(self):
        if not self.target_path:
            messagebox.showwarning("Warning", "Please select a folder first!")
            return

        # dosya uzantıları sözlüğü
        extension_map = {
            'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg'],
            'Documents': ['.pdf', '.docx', '.txt', '.xlsx', '.pptx', '.csv'],
            'Videos': ['.mp4', '.mkv', '.mov', '.avi'],
            'Music': ['.mp3', '.wav', '.flac'],
            'Archives': ['.zip', '.rar', '.7z', '.tar'],
            'Setups': ['.exe', '.msi']
        }

        try:
            count = 0
            for filename in os.listdir(self.target_path):
                filepath = os.path.join(self.target_path, filename)

                
                if os.path.isdir(filepath) or filename == "KilicOrganizer.py":
                    continue

                # uzantıyı al
                ext = os.path.splitext(filename)[1].lower()

                # hangi klasöre gideceğini bul
                target_folder = "Others"
                for folder, exts in extension_map.items():
                    if ext in exts:
                        target_folder = folder
                        break

                # klasörü oluştur 
                dest_dir = os.path.join(self.target_path, target_folder)
                if not os.path.exists(dest_dir):
                    os.makedirs(dest_dir)

                # dosyayı taşı
                shutil.move(filepath, os.path.join(dest_dir, filename))
                count += 1

            messagebox.showinfo("Success", f"Organization complete!\n{count} files moved to their new homes.")
        
        except Exception as e:
            messagebox.showerror("Error", f"Something went wrong: {e}")

if __name__ == "__main__":
    app = KilicOrganizer()
    app.mainloop()
