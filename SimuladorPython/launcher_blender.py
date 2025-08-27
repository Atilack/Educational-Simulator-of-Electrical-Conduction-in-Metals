import tkinter as tk
from tkinter import messagebox
import subprocess
import os
import sys
from PIL import Image, ImageTk
import pandas as pd
import matplotlib.pyplot as plt

PROJECTS_FOLDER = "projects"

def open_file(base_name):
    folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), PROJECTS_FOLDER)
    if not os.path.exists(folder):
        messagebox.showerror("Error", f"The folder '{PROJECTS_FOLDER}' was not found.")
        return
    for file in os.listdir(folder):
        if file.startswith(base_name):
            path = os.path.join(folder, file)
            try:
                if os.name == 'nt':
                    os.startfile(path)
                elif os.name == 'posix':
                    subprocess.Popen(['xdg-open' if sys.platform.startswith('linux') else 'open', path])
                else:
                    messagebox.showerror("Error", "Operating system not supported.")
                return
            except Exception as e:
                messagebox.showerror("Error", f"Error opening the file:\n{e}")
                return
    messagebox.showerror("Error", f"No file found with the name '{base_name}' in the folder '{PROJECTS_FOLDER}'.")

def show_chart(csv_path, columns, chart_type, title, xlabel, ylabel, color='blue', bins=30):
    try:
        df = pd.read_csv(csv_path, encoding='latin1')
        if all(col in df.columns for col in columns):
            df = df.rename(columns=dict(zip(columns, ['x', 'y'])))
            plt.figure(figsize=(8, 5))
            plt.gcf().canvas.manager.set_window_title(title)
            if chart_type == 'line':
                plt.plot(df['x'], df['y'], marker='o', linestyle='-', color=color)
            elif chart_type == 'bar':
                plt.bar(df['x'], df['y'], color=color, edgecolor='black')
            elif chart_type == 'hist':
                plt.hist(df['x'], bins=bins, weights=df['y'], color=color, edgecolor='black')
            plt.title(title)
            plt.xlabel(xlabel)
            plt.ylabel(ylabel)
            plt.grid(True)
            plt.tight_layout()
            plt.show()
        else:
            messagebox.showerror("Error", "Expected columns were not found in the CSV.")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to generate chart:\n{e}")

def show_accumulated_chart(csv_path, columns, title, xlabel, ylabel, color='darkorange'):
    try:
        df = pd.read_csv(csv_path, encoding='latin1')
        if all(col in df.columns for col in columns):
            df = df.rename(columns=dict(zip(columns, ['x', 'y'])))
            plt.figure(figsize=(10, 5))
            plt.gcf().canvas.manager.set_window_title(title)
            plt.plot(df['x'], df['y'], color=color, linewidth=2)
            plt.title(title, fontsize=14)
            plt.xlabel(xlabel, fontsize=12)
            plt.ylabel(ylabel, fontsize=12)
            plt.grid(True, linestyle='--', alpha=0.6)
            plt.tight_layout()
            plt.show()
        else:
            messagebox.showerror("Error", f"Columns '{columns[0]}' and '{columns[1]}' were not found in the CSV.")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to generate chart:\n{e}")

def charts_config(system):
    folder = f"Charts {system}"
    return [
        ("1 - Current Density (J) VS. Electric Field (E)",
         lambda: show_chart(
             os.path.join(os.path.dirname(os.path.abspath(__file__)), "projects", folder, f"1. current_density_{system}.csv"),
             ['Electric Field [V/m]', 'Current Density [A/mÂ²]'],
             'line',
             f"Current Density (J) vs. Electric Field (E) - {system}",
             "Electric Field (E) [V/m]", "Current Density (J) [A/m²]", 'orange')),
        ("2 - Average Electron Velocity VS. Time",
         lambda: show_chart(
             os.path.join(os.path.dirname(os.path.abspath(__file__)), "projects", folder, f"2. average_velocity_{system}.csv"),
             ['Frame', 'Average Velocity (m/s)'],
             'line',
             f"Average Electron Velocity vs. Time - {system}",
             "Time (Frame)", "Average Velocity (m/s)", 'blue')),
        ("3 - Average Kinetic Energy VS. Time",
         lambda: show_chart(
             os.path.join(os.path.dirname(os.path.abspath(__file__)), "projects", folder, f"3. average_kinetic_energy_{system}.csv"),
             ['Frame', 'Average Kinetic Energy (J)'],
             'line',
             f"Average Kinetic Energy vs. Time - {system}",
             "Time (Frame)", "Average Kinetic Energy [a.u.]", 'green')),
        ("4 - Mean Free Time Between Collisions VS. Time",
         lambda: show_chart(
             os.path.join(os.path.dirname(os.path.abspath(__file__)), "projects", folder, f"4. mean_collision_time_{system}.csv"),
             ['Frame', 'Mean Free Time (s)'],
             'line',
             f"Mean Free Time vs. Frame - {system}",
             "Frame", "Mean Free Time [frames]", 'purple')),
        ("5 - Number of Collisions per Frame",
         lambda: show_chart(
             os.path.join(os.path.dirname(os.path.abspath(__file__)), "projects", folder, f"5. collisions_per_frame_{system}.csv"),
             ['Frame', 'Number of Collisions'],
             'line',
             f"Number of Collisions per Frame - {system}",
             "Frame", "Number of Collisions", 'green')),
        ("6 - Electron Velocity Distribution (Histogram)",
         lambda: show_chart(
             os.path.join(os.path.dirname(os.path.abspath(__file__)), "projects", folder, f"6. velocity_distribution_{system}.csv"),
             ['Velocity (m/s)', 'Frequency'],
             'hist',
             f"Electron Velocity Distribution - {system}",
             "Velocity [a.u.]", "Frequency", 'skyblue')),
        ("7 - Spatial Distribution of Electrons (X Axis)",
         lambda: show_chart(
             os.path.join(os.path.dirname(os.path.abspath(__file__)), "projects", folder, f"7. spatial_distribution_{system}.csv"),
             ['Position X (m)', 'Frequency'],
             'bar',
             f"Spatial Distribution of Electrons along X Axis - {system}",
             "Position X [a.u.]", "Electron Frequency", 'mediumslateblue')),
        ("8 - Number of Electrons Crossing from One Side to the Other VS. Time",
         lambda: show_accumulated_chart(
             os.path.join(os.path.dirname(os.path.abspath(__file__)), "projects", folder, f"8. electrons_crossed_{system}.csv"),
             ['Frame', 'Position Z (m)'],
             f"Electrons Crossing from One Side to the Other (Accumulated) - {system}",
             "Frame", "Accumulated Crossings"))
    ]

def open_charts(system):
    window = tk.Toplevel()
    window.title(f"Charts of the {system} System")
    window.geometry("600x450")
    window.resizable(False, False)
    tk.Label(window, text=f"Charts of the {system} System", font=("Helvetica", 16, "bold")).pack(pady=10)
    for text, func in charts_config(system):
        tk.Button(window, text=text, font=("Helvetica", 12), width=60, height=1, command=func).pack(pady=4)

def create_interface():
    root = tk.Tk()
    root.title("Educational Simulator of Electrical Conduction in Metals")
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    root.geometry(f"{screen_width}x{screen_height}")
    root.resizable(False, False)
    try:
        background_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "background.jpg")
        background_img = Image.open(background_path)
        background_img = background_img.resize((screen_width, screen_height))
        background_tk = ImageTk.PhotoImage(background_img)
        bg_label = tk.Label(root, image=background_tk)
        bg_label.place(x=0, y=0, relwidth=1, relheight=1)
    except:
        pass

    button_width = 30
    button_height = 3
    font_btn = ("Helvetica", 14, "bold")
    font_label = ("Helvetica", 12)
    pos_y = int(screen_height * 0.75)
    pos_x1 = int(screen_width * 0.1)
    pos_x2 = int(screen_width * 0.4)
    pos_x3 = int(screen_width * 0.7)

    def complete_action(system, base_name):
        open_file(base_name)
        open_charts(system)

    tk.Button(root, text="BCC Simulator \n(Body-Centered Cubic)",
              width=button_width, height=button_height,
              font=font_btn, cursor="hand2",
              bg="#4CAF50", fg="white",
              activebackground="#388E3C", activeforeground="white",
              command=lambda: complete_action("BCC", "Project1")
              ).place(x=pos_x1, y=pos_y)

    tk.Button(root, text="FCC Simulator \n(Face-Centered Cubic)",
              width=button_width, height=button_height,
              font=font_btn, cursor="hand2",
              bg="#2196F3", fg="white",
              activebackground="#1976D2", activeforeground="white",
              command=lambda: complete_action("FCC", "Project2")
              ).place(x=pos_x2, y=pos_y)

    tk.Button(root, text="HCP Simulator \n(Hexagonal Close-Packed)",
              width=button_width, height=button_height,
              font=font_btn, cursor="hand2",
              bg="#F44336", fg="white",
              activebackground="#C62828", activeforeground="white",
              command=lambda: complete_action("HCP", "Project3")
              ).place(x=pos_x3, y=pos_y)

    label_y = pos_y + 100

    def center_label(text, pos_x, avg_char_width=7):
        text_width = len(max(text.split("\n"), key=len)) * avg_char_width
        return pos_x + (button_width * 7) // 2 - text_width // 2

    texts = [
        ("Fe, W, V, Mo \nAt high temperatures: Ti, Zr", pos_x1),
        ("Cu, Ag, Au, Pt, Al, Ni, Pb \nAt high temperatures: Fe", pos_x2),
        ("Ti, Zr, Mg, Zn, Be, Cd", pos_x3)
    ]
    for text, pos_x in texts:
        label_x = center_label(text, pos_x)
        tk.Label(root, text=text, font=font_label, bg="white", justify="center").place(x=label_x, y=label_y)

    root.mainloop()

if __name__ == "__main__":
    create_interface()
