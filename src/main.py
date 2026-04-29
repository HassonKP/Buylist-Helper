#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
BuyList Helper - Inventory Management Tool
Checks trading card inventory against Shopify

Main Application: CSVUploaderApp class with GUI and data handling.
Methods organized by functionality: initialization, UI setup, file handling,
data display, and Shopify API integration.
"""

import sys
import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import csv
from dotenv import load_dotenv

# Handle imports - works both as module and direct script
try:
    from .shopify_api import ShopifyAPI
except ImportError:
    from shopify_api import ShopifyAPI

# Add src directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Load environment variables from config folder
config_path = os.path.join(
    os.path.dirname(os.path.dirname(__file__)), 'config', '.env'
)
load_dotenv(config_path)

SHOPIFY_STORE_DOMAIN = os.getenv("SHOPIFY_STORE_DOMAIN")
SHOPIFY_API_TOKEN = os.getenv("SHOPIFY_ADMIN_API_ACCESS_TOKEN")


class CSVUploaderApp:
    """
    Main application class for BuyList Helper GUI.
    
    Handles CSV loading, data display, and Shopify inventory checks.
    """
    
    # ============================================================================
    # INITIALIZATION & SETUP
    # ============================================================================
    
    def __init__(self, root):
        self.root = root
        self.root.title("Buylist Helper")
        self.root.geometry("800x600")
        self.root.resizable(True, True)
        
        # Store current file path
        self.current_file = None
        self.current_data = []
        self.shopify_inventory = {}  # Store Shopify inventory data
        
        # Create custom style for highlighting
        self.setup_styles()
        
        # Center window on screen
        self.center_window()
        
        # Create UI elements
        self.create_widgets()
        
    def center_window(self):
        """Center the window on the screen"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def setup_styles(self):
        """Setup custom styles for Treeview highlighting"""
        style = ttk.Style()
        style.configure(
            "Treeview",
            rowheight=25
        )
        style.configure(
            "HighlightRow.Treeview",
            background="#ffcccc"
        )
        style.map(
            "Treeview",
            background=[("selected", "#0078d4")],
            foreground=[("selected", "white")]
        )
    
    def create_widgets(self):
        """Create GUI widgets"""
        # Top frame for buttons
        top_frame = tk.Frame(self.root)
        top_frame.pack(pady=10, padx=10, fill=tk.X)
        
        # Title label
        title_label = tk.Label(
            top_frame,
            text="Buylist Helper",
            font=("Arial", 18, "bold")
        )
        title_label.pack(side=tk.LEFT, padx=5)
        
        # Upload button
        upload_button = tk.Button(
            top_frame,
            text="Select CSV File",
            command=self.upload_file,
            font=("Arial", 11),
            bg="#4CAF50",
            fg="white",
            padx=15,
            pady=8,
            cursor="hand2"
        )
        upload_button.pack(side=tk.LEFT, padx=5)
        
        # File path label
        self.file_label = tk.Label(
            top_frame,
            text="No file selected",
            font=("Arial", 10),
            fg="gray"
        )
        self.file_label.pack(side=tk.LEFT, padx=5)
        
        # Check Shopify inventory button
        check_shopify_button = tk.Button(
            top_frame,
            text="Check Shopify Inventory",
            command=self.check_shopify_inventory,
            font=("Arial", 11),
            bg="#00AA44",
            fg="white",
            padx=15,
            pady=8,
            cursor="hand2"
        )
        check_shopify_button.pack(side=tk.LEFT, padx=5)
        
        # Table frame with scrollbars
        table_frame = tk.Frame(self.root)
        table_frame.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)
        
        # Configure grid weights for the table frame
        table_frame.grid_rowconfigure(0, weight=1)
        table_frame.grid_columnconfigure(0, weight=1)
        
        # Create Treeview (table)
        self.tree = ttk.Treeview(table_frame)
        self.tree.grid(row=0, column=0, sticky='nsew')
        
        # Add vertical scrollbar
        scrollbar_v = ttk.Scrollbar(
            table_frame,
            orient=tk.VERTICAL,
            command=self.tree.yview
        )
        scrollbar_v.grid(row=0, column=1, sticky='ns')
        self.tree.configure(yscroll=scrollbar_v.set)
        
        # Add horizontal scrollbar
        scrollbar_h = ttk.Scrollbar(
            table_frame,
            orient=tk.HORIZONTAL,
            command=self.tree.xview
        )
        scrollbar_h.grid(row=1, column=0, sticky='ew')
        self.tree.configure(xscroll=scrollbar_h.set)
    
    # ============================================================================
    # FILE HANDLING
    # ============================================================================
    
    def upload_file(self):
        """Open file dialog and process CSV file"""
        file_path = filedialog.askopenfilename(
            title="Select a CSV file",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        
        if file_path:
            try:
                # Read the CSV file
                with open(file_path, 'r', encoding='utf-8') as file:
                    csv_reader = csv.reader(file)
                    rows = list(csv_reader)
                    
                    if rows:
                        self.current_file = file_path
                        
                        # Add formatted column automatically
                        formatted_rows = self.add_formatted_column_data(rows)
                        self.current_data = formatted_rows
                        
                        # Update file label
                        self.file_label.config(
                            text=(f"File: {os.path.basename(file_path)} "
                                  f"({len(formatted_rows) - 1} rows)"),
                            fg="green"
                        )
                        
                        # Display data in table
                        self.display_table(formatted_rows)
                        
                        messagebox.showinfo(
                            "Success",
                            f"File loaded successfully!\n\n"
                            f"Rows: {len(formatted_rows) - 1}\n"
                            f"Columns: {len(formatted_rows[0]) if formatted_rows else 0}"
                        )
                    else:
                        messagebox.showwarning(
                            "Empty File",
                            "The CSV file is empty."
                        )
            except Exception as e:
                messagebox.showerror(
                    "Error",
                    f"Error reading file:\n{str(e)}"
                )
    
    # ============================================================================
    # DATA DISPLAY & RENDERING
    # ============================================================================
    
    def display_table(self, rows):
        """Display CSV data in a table"""
        if not rows:
            return
        
        # Clear existing data
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        if not rows:
            return
        
        # Get headers from first row
        headers = list(rows[0])
        
        # Find Quantity and Card column indices
        quantity_index = -1
        card_index = -1
        try:
            quantity_index = headers.index("Quantity")
            card_index = headers.index("Card")
        except ValueError:
            pass
        
        # Configure columns
        self.tree['columns'] = headers
        self.tree.column('#0', width=0, stretch=tk.NO)
        
        # Create column headings
        for header in headers:
            self.tree.column(header, anchor=tk.W, width=100)
            self.tree.heading(header, text=header, anchor=tk.W)
        
        # Insert data rows
        for i, row in enumerate(rows[1:], 1):
            # Check quantity and Shopify inventory
            tags = []
            if quantity_index >= 0 and quantity_index < len(row):
                try:
                    csv_qty = int(row[quantity_index])
                    # Get card name for Shopify lookup
                    shopify_qty = 0
                    card_name = None
                    if card_index >= 0 and card_index < len(row):
                        card_name = row[card_index]
                        shopify_qty = self.shopify_inventory.get(
                            card_name,
                            -1  # Use -1 as "not searched" marker
                        )

                    # Apply highlighting logic:
                    # YELLOW: Highlight if CSV Quantity + Shopify Quantity > 5
                    if shopify_qty >= 0:  # Only if we searched
                        total_qty = csv_qty + shopify_qty
                        if total_qty > 5:
                            tags = ["highlight_yellow"]

                except (ValueError, TypeError):
                    pass

            self.tree.insert(
                parent='',
                index='end',
                iid=i,
                values=row,
                tags=tags
            )

        # Configure tag colors
        self.tree.tag_configure(
            "highlight_red",
            background="#ff6666",
            foreground="black"
        )
        self.tree.tag_configure(
            "highlight_yellow",
            background="#ffff99",
            foreground="black"
        )

    def add_formatted_column_data(self, rows):
        """Format data by adding 'Card [Set]' column internally"""
        if not rows or len(rows) < 2:
            return rows

        headers = rows[0]

        # Find indices for Card and Set columns
        try:
            card_index = headers.index("Card")
            set_index = headers.index("Set")
        except ValueError:
            # If columns don't exist, return original data
            return rows
        
        # Create new formatted data with the combined column
        formatted_data = [headers]
        
        for row in rows[1:]:
            card = row[card_index] if card_index < len(row) else ""
            set_val = row[set_index] if set_index < len(row) else ""
            formatted = f"{card} [{set_val}]"
            # Store formatted value for Shopify API search
            formatted_data.append(row + [formatted])
        
        return formatted_data
    
    def add_formatted_column(self):
        """Add a formatted 'Card [Set]' column"""
        if not self.current_data or len(self.current_data) < 2:
            messagebox.showwarning(
                "No Data",
                "Please load a CSV file first."
            )
            return
        
        headers = self.current_data[0]
        
        # Find indices for Card and Set columns
        try:
            card_index = headers.index("Card")
            set_index = headers.index("Set")
        except ValueError:
            messagebox.showerror(
                "Error",
                "Could not find 'Card' or 'Set' columns in CSV."
            )
            return
        
        # Create new formatted data with the combined column
        formatted_data = [headers + ["Formatted"]]
        
        for row in self.current_data[1:]:
            card = row[card_index] if card_index < len(row) else ""
            set_val = row[set_index] if set_index < len(row) else ""
            formatted = f"{card} [{set_val}]"
            formatted_data.append(row + [formatted])
        
        # Update current data
        self.current_data = formatted_data
        
        # Refresh the display
        self.display_table(formatted_data)
        
        messagebox.showinfo(
            "Success",
            "Formatted 'Card [Set]' column added!\n\n"
            "New column: Formatted"
        )
    
    # ============================================================================
    # SHOPIFY API INTEGRATION
    # ============================================================================
    
    def check_shopify_inventory(self):
        """Check Shopify inventory for all cards in CSV"""
        if not self.current_data or len(self.current_data) < 2:
            messagebox.showwarning(
                "No Data",
                "Please load a CSV file first."
            )
            return
        
        if not (SHOPIFY_STORE_DOMAIN and SHOPIFY_API_TOKEN):
            messagebox.showerror(
                "Shopify Not Configured",
                "SHOPIFY_STORE_DOMAIN or API token not in .env"
            )
            return
        
        # Extract card names from CSV
        headers = self.current_data[0]
        try:
            card_index = headers.index("Card")
        except ValueError:
            messagebox.showerror(
                "Error",
                "Could not find 'Card' column in CSV."
            )
            return
        
        # Build list of card names
        card_names = []
        for row in self.current_data[1:]:
            if card_index < len(row):
                card_names.append(row[card_index])
        
        if not card_names:
            messagebox.showwarning(
                "No Cards",
                "No cards found in CSV."
            )
            return
        
        # Show progress dialog
        progress_window = tk.Toplevel(self.root)
        progress_window.title("Checking Shopify...")
        progress_window.geometry("400x150")
        progress_window.resizable(False, False)

        status_label = tk.Label(
            progress_window,
            text="Checking Shopify inventory...",
            font=("Arial", 11)
        )
        status_label.pack(pady=10)

        progress_bar = ttk.Progressbar(
            progress_window,
            length=300,
            mode='determinate',
            maximum=len(card_names)
        )
        progress_bar.pack(pady=10, padx=20)

        count_label = tk.Label(
            progress_window,
            text="0/0",
            font=("Arial", 9)
        )
        count_label.pack(pady=5)

        self.root.update()

        try:
            # Initialize Shopify API
            shopify = ShopifyAPI()

            # Test connection first
            if not shopify.test_connection():
                progress_window.destroy()
                messagebox.showerror(
                    "Shopify Error",
                    "Could not connect to Shopify API.\n"
                    "Check credentials in .env"
                )
                return

            # Check inventory for each card
            self.shopify_inventory = {}
            found_count = 0
            not_found_count = 0

            for idx, card_name in enumerate(card_names, 1):
                # Update progress
                progress_bar['value'] = idx
                count_label.config(
                    text=f"{idx}/{len(card_names)} - {card_name}"
                )
                self.root.update()

                try:
                    inventory_data = shopify.get_inventory_summary(
                        card_name
                    )

                    if inventory_data:
                        # Sum total inventory across all
                        # variants/locations
                        total = 0
                        for variant in inventory_data.get(
                            "variants",
                            []
                        ):
                            for loc in variant.get("locations", []):
                                total += loc.get("available", 0)

                        self.shopify_inventory[card_name] = total
                        found_count += 1
                    else:
                        self.shopify_inventory[card_name] = 0
                        not_found_count += 1
                except Exception as e:
                    # Continue on individual card errors
                    print(f"Error checking {card_name}: {e}")
                    self.shopify_inventory[card_name] = 0
                    not_found_count += 1

            progress_window.destroy()

            # Refresh table display with new Shopify data
            self.display_table(self.current_data)

            # Show summary
            messagebox.showinfo(
                "Shopify Inventory Check Complete",
                f"Checked {len(card_names)} cards:\n"
                f"[FOUND] {found_count}\n"
                f"[NOT FOUND] {not_found_count}\n\n"
                f"Rows highlighted if CSV + Shopify > 5 total"
            )
        
        except Exception as e:
            progress_window.destroy()
            messagebox.showerror(
                "Error",
                f"Shopify check failed:\n{str(e)}"
            )
    
    def check_prices(self):
        """Placeholder - JustTCG price checking removed"""
        messagebox.showwarning(
            "No Data",
            "Please load a CSV file first."
        )
        return


def main():
    root = tk.Tk()
    CSVUploaderApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
if __name__ == "__main__":
    main()
