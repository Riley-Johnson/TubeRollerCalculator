import tkinter as tk
from tkinter import ttk, messagebox
import math
from scipy.optimize import fsolve
from PIL import Image, ImageTk
import numpy as np

# Global variables for GUI elements
width_var = None
diameter_var = None
tube_length_var = None
overlap_var = None
theta_result = None
length_result = None
layers_var = None
thickness_var = None

def calculate_theta(width, diameter):
    # Calculate theta assuming no overlap
    theta = math.asin(width / (math.pi * diameter))
    return theta

def overlap_equation(theta, width, diameter, overlap):
    # Equation for theta WITH overlap
    w = width
    sigma = overlap
    D = diameter
    theta = np.asarray(theta)

    # Left side
    left_side = np.sin(theta)

    # Right side
    numerator = w ** 2 - sigma ** 2 * np.cos(theta) ** 2
    denominator = np.pi * D * (w + sigma * np.cos(theta))
    right_side = numerator / denominator

    return left_side - right_side


def calculate_theta_with_overlap(width, diameter, overlap):
    # Solve theta with overlap equation using scipy
    theta_guess = calculate_theta(width, diameter)
    theta_solution = fsolve(overlap_equation, theta_guess, args=(width, diameter, overlap))

    return theta_solution[0]

def calculate_length(tube_length, theta, diameter, width):
    # Calculate the length of a given paper strip
    length = tube_length / math.sin(theta) + math.sqrt((math.pi * diameter) ** 2 - width ** 2)
    return length

def calculate():
    try:
        # Define values
        width = float(width_var.get())
        diameter = float(diameter_var.get())
        tube_length = float(tube_length_var.get())
        overlap = float(overlap_var.get())
        layers = int(layers_var.get())
        thickness = float(thickness_var.get())

        if width <= 0 or diameter <= 0 or tube_length <= 0 or overlap < 0 or thickness <= 0:
            messagebox.showerror("Error", "All inputs must be positive numbers")
            return
        if layers < 1:
            messagebox.showerror("Error", "Layers must be a natural number")
            return

        # Clear table
        for row in layer_table.get_children():
            layer_table.delete(row)

        # Loop through layers
        total_length = 0
        current_diameter = diameter

        for i in range(layers):
            current_overlap = overlap if i == 0 else 0
            theta = calculate_theta_with_overlap(width, current_diameter, current_overlap)
            segment_length = calculate_length(tube_length, theta, current_diameter, width)
            total_length += segment_length

            # Insert layer values into table
            layer_table.insert("", "end", values=(
                i + 1,
                f"{round(math.degrees(theta), 2):.2f}",
                f"{round(segment_length, 2):.2f}"
            ))
            current_diameter += 2 * thickness

        # Show total length
        length_result.config(text=f"{round(total_length, 2):.2f}")

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numeric values")
    except Exception as e:
        messagebox.showerror("Error", f"Calculation error: {str(e)}")


def clear_all():
    # Clear all boxes
    width_var.set("")
    diameter_var.set("")
    tube_length_var.set("")
    overlap_var.set("")
    layers_var.set("")
    thickness_var.set("")
    length_result.config(text="")
    for row in layer_table.get_children():
        layer_table.delete(row)

def main():
    global width_var, diameter_var, tube_length_var, overlap_var, length_result, layers_var, thickness_var, layer_table

    root = tk.Tk()
    root.title("Spiral Wound Tube Calculator")
    root.geometry("880x525")
    root.resizable(False, False)

    # Main frame with padding
    main_frame = ttk.Frame(root, padding="20")
    main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

    # Configure grid weights
    root.columnconfigure(0, weight=0)
    root.rowconfigure(0, weight=0)
    main_frame.columnconfigure(1, weight=0)

    # Title
    title_label = ttk.Label(main_frame, text="Spiral Wound Tube Calculator", font=('Arial', 14, 'bold'))
    title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))

    # Input Parameters Section
    input_frame = ttk.LabelFrame(main_frame, text="Input Parameters", padding="10")
    input_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 20))
    input_frame.columnconfigure(1, weight=1)

    # Width parameter
    ttk.Label(input_frame, text="Width:").grid(row=0, column=0, sticky=tk.W, pady=5)
    width_var = tk.StringVar()
    width_entry = ttk.Entry(input_frame, textvariable=width_var, width=15)
    width_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=5)

    # Diameter parameter
    ttk.Label(input_frame, text="Diameter:").grid(row=1, column=0, sticky=tk.W, pady=5)
    diameter_var = tk.StringVar()
    diameter_entry = ttk.Entry(input_frame, textvariable=diameter_var, width=15)
    diameter_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=5)

    # Tube length parameter
    ttk.Label(input_frame, text="Tube Length:").grid(row=2, column=0, sticky=tk.W, pady=5)
    tube_length_var = tk.StringVar()
    tube_length_entry = ttk.Entry(input_frame, textvariable=tube_length_var, width=15)
    tube_length_entry.grid(row=2, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=5)

    # Overlap parameter
    ttk.Label(input_frame, text="First Layer Overlap:").grid(row=4, column=0, sticky=tk.W, pady=5)
    overlap_var = tk.StringVar()
    overlap_entry = ttk.Entry(input_frame, textvariable=overlap_var, width=15)
    overlap_entry.grid(row=4, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=5)

    # Number of layers parameter
    ttk.Label(input_frame, text="Number of Layers:").grid(row=5, column=0, sticky=tk.W, pady=5)
    layers_var = tk.StringVar()
    layers_entry = ttk.Entry(input_frame, textvariable=layers_var, width=15)
    layers_entry.grid(row=5, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=5)

    # Strip thickness parameter
    ttk.Label(input_frame, text="Strip Thickness:").grid(row=6, column=0, sticky=tk.W, pady=5)
    thickness_var = tk.StringVar()
    thickness_entry = ttk.Entry(input_frame, textvariable=thickness_var, width=15)
    thickness_entry.grid(row=6, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=5)

    # Calculate button
    calc_button = ttk.Button(main_frame, text="Calculate", command=calculate)
    calc_button.grid(row=2, column=0, columnspan=2, pady=5)

    # Results section
    results_frame = ttk.LabelFrame(main_frame, text="Results", padding="10")
    results_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 20))
    results_frame.columnconfigure(1, weight=1)

    # Length result
    ttk.Label(results_frame, text="Total Length:").grid(row=1, column=0, sticky=tk.W, pady=5)
    length_result = ttk.Label(results_frame, text="", relief="sunken", width=20)
    length_result.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=5)

    # Right-side frame for table
    table_frame = ttk.LabelFrame(main_frame, text="Layer Table", padding="10")
    table_frame.grid(row=1, column=2, rowspan=4, sticky=(tk.N, tk.S, tk.E, tk.W), padx=(20, 0))
    table_frame.columnconfigure(0, weight=1)
    table_frame.rowconfigure(0, weight=1)

    # Treeview table
    columns = ("Layer", "Theta (deg)", "Length")
    layer_table = ttk.Treeview(table_frame, columns=columns, show="headings", height=12)
    for col in columns:
        layer_table.heading(col, text=col)
        layer_table.column(col, anchor="center", width=100)

    layer_table.grid(row=0, column=0, sticky="nsew")

    # Add scrollbar
    scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=layer_table.yview)
    layer_table.configure(yscrollcommand=scrollbar.set)
    scrollbar.grid(row=0, column=1, sticky="ns")

    # Image frame
    image_frame = ttk.LabelFrame(main_frame, text="Diagram", padding="10")
    image_frame.grid(row=1, column=3, rowspan=4, sticky=(tk.N, tk.E, tk.S), padx=(20, 0))

    # Load and resize the image
    try:
        img = Image.open("diagram.png")
        img = img.resize((150, 375), Image.LANCZOS)
        img_tk = ImageTk.PhotoImage(img)
        image_label = ttk.Label(image_frame, image=img_tk)
        image_label.image = img_tk
        image_label.pack()
    except Exception as e:
        error_label = ttk.Label(image_frame, text=f"Image error:\n{e}", foreground="red")
        error_label.pack()

    # Clear button
    clear_button = ttk.Button(main_frame, text="Clear All", command=clear_all)
    clear_button.grid(row=5, column=0, columnspan=2, pady=5)

    main_frame.columnconfigure(3, weight=0)

    # Credit label
    credit_label = ttk.Label(main_frame, text="Created by Riley Johnson", font=("Arial", 8), anchor="e")
    credit_label.grid(row=5, column=3, sticky="e", padx=10, pady=5)

    root.mainloop()


if __name__ == "__main__":
    main()