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
import time
import json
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
RULE_SETTINGS_PATH = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    'config',
    'rule_settings.json'
)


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
        self.shopify_inventory = {}  # Backward-compatible card totals
        self.shopify_inventory_by_card = {}
        self.shopify_inventory_by_lookup = {}
        self.inventory_breakdown_by_card = {}
        self.condition_breakdown_by_card = {}
        self.table_row_context = {}
        self.tooltip_window = None
        self.tooltip_label = None
        self.last_tooltip_signature = None
        self.rule_settings_path = RULE_SETTINGS_PATH
        self.rule_settings = self.load_rule_settings()
        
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
        # Top frame for title, actions, and file status
        top_frame = tk.Frame(self.root)
        top_frame.pack(pady=10, padx=10, fill=tk.X)
        
        # Title label
        title_label = tk.Label(
            top_frame,
            text="Buylist Helper",
            font=("Arial", 18, "bold")
        )
        title_label.pack(anchor='w', padx=5)

        # Buttons row (responsive)
        button_frame = tk.Frame(top_frame)
        button_frame.pack(fill=tk.X, padx=5, pady=(8, 0))
        button_frame.grid_columnconfigure(0, weight=1)
        button_frame.grid_columnconfigure(1, weight=1)
        button_frame.grid_columnconfigure(2, weight=1)
        
        # Upload button
        upload_button = tk.Button(
            button_frame,
            text="Select CSV File",
            command=self.upload_file,
            font=("Arial", 11),
            bg="#4CAF50",
            fg="white",
            padx=15,
            pady=8,
            cursor="hand2"
        )
        upload_button.grid(row=0, column=0, padx=(0, 5), sticky='ew')

        # Check Shopify inventory button
        check_shopify_button = tk.Button(
            button_frame,
            text="Check Shopify Inventory",
            command=self.check_shopify_inventory,
            font=("Arial", 11),
            bg="#00AA44",
            fg="white",
            padx=15,
            pady=8,
            cursor="hand2"
        )
        check_shopify_button.grid(row=0, column=1, padx=(5, 0), sticky='ew')

        settings_button = tk.Button(
            button_frame,
            text="Rules Settings",
            command=self.open_rules_settings,
            font=("Arial", 11),
            bg="#1F6AA5",
            fg="white",
            padx=15,
            pady=8,
            cursor="hand2"
        )
        settings_button.grid(row=0, column=2, padx=(5, 0), sticky='ew')
        
        # File path label
        self.file_label = tk.Label(
            top_frame,
            text="No file selected",
            font=("Arial", 10),
            fg="gray",
            anchor='w',
            justify=tk.LEFT
        )
        self.file_label.pack(fill=tk.X, padx=5, pady=(8, 0))
        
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
        self.tree.bind("<Motion>", self.on_tree_hover)
        self.tree.bind("<Leave>", self.hide_tooltip)

    def show_tooltip(self, text, x_root, y_root):
        """Show a small hover tooltip near cursor position."""
        if not text:
            self.hide_tooltip()
            return

        if self.tooltip_window is None:
            self.tooltip_window = tk.Toplevel(self.root)
            self.tooltip_window.overrideredirect(True)
            self.tooltip_window.attributes("-topmost", True)
            self.tooltip_label = tk.Label(
                self.tooltip_window,
                text=text,
                justify=tk.LEFT,
                background="#fffbe6",
                foreground="#222222",
                relief=tk.SOLID,
                borderwidth=1,
                padx=8,
                pady=6,
                font=("Arial", 9)
            )
            self.tooltip_label.pack()
        else:
            self.tooltip_label.config(text=text)

        self.tooltip_window.geometry(f"+{x_root + 14}+{y_root + 14}")
        self.tooltip_window.deiconify()

    def hide_tooltip(self, _event=None):
        """Hide hover tooltip if currently shown."""
        self.last_tooltip_signature = None
        if self.tooltip_window is not None:
            self.tooltip_window.withdraw()

    def build_all_sets_tooltip(self, card_name):
        """Build tooltip text for card-wide inventory context."""
        total = self.shopify_inventory_by_card.get(card_name)
        if total is None:
            return ""

        lines = [
            f"Card: {card_name}",
            f"Inventory (All Sets): {total}",
        ]

        details = self.inventory_breakdown_by_card.get(card_name, [])
        if details:
            set_totals = {}
            for item in details:
                set_name = item.get("set_name", "")
                qty = item.get("qty", 0)
                set_totals[set_name] = set_totals.get(set_name, 0) + qty

            lines.append("")
            lines.append("Set Totals:")
            for set_name, qty in sorted(set_totals.items()):
                lines.append(f"{set_name}: {qty}")

        return "\n".join(lines)

    def build_exact_variant_tooltip(self, row_ctx):
        """Build tooltip text for exact card and condition context."""
        lookup_key = row_ctx.get("lookup_key", "")
        card_name = row_ctx.get("card_name", "")
        printing = row_ctx.get("printing", "")
        condition = row_ctx.get("condition", "")

        exact_qty = self.shopify_inventory_by_lookup.get(lookup_key)
        if exact_qty is None:
            return ""

        condition_totals = self.condition_breakdown_by_card.get(card_name, {})

        lines = [
            f"Card: {card_name}",
            f"Inventory (Exact Variant): {exact_qty}",
            f"Variant: {printing} / {condition}",
        ]

        if condition_totals:
            lines.append("")
            lines.append("Condition Totals:")
            for cond, qty in sorted(condition_totals.items()):
                lines.append(f"{cond}: {qty}")

        return "\n".join(lines)

    def on_tree_hover(self, event):
        """Show inventory tooltips when hovering inventory columns."""
        row_id = self.tree.identify_row(event.y)
        col_id = self.tree.identify_column(event.x)
        if not row_id or not col_id:
            self.hide_tooltip()
            return

        if not col_id.startswith('#'):
            self.hide_tooltip()
            return

        try:
            col_index = int(col_id[1:]) - 1
        except ValueError:
            self.hide_tooltip()
            return

        columns = list(self.tree["columns"])
        if col_index < 0 or col_index >= len(columns):
            self.hide_tooltip()
            return

        col_name = columns[col_index]
        row_ctx = self.table_row_context.get(str(row_id), {})
        if not row_ctx:
            self.hide_tooltip()
            return

        tooltip_text = ""
        if col_name == "Inventory":
            tooltip_text = self.build_exact_variant_tooltip(row_ctx)
        elif col_name == "Inventory (All Sets)":
            tooltip_text = self.build_all_sets_tooltip(
                row_ctx.get("card_name", "")
            )
        else:
            self.hide_tooltip()
            return

        signature = (str(row_id), col_name, tooltip_text)
        if signature == self.last_tooltip_signature:
            return

        self.last_tooltip_signature = signature
        self.show_tooltip(tooltip_text, event.x_root, event.y_root)
    
    # ============================================================================
    # FILE HANDLING
    # ============================================================================

    def get_default_rule_settings(self):
        """Return default buylist rule settings."""
        return {
            "desired_inventory_per_set": 5,
            "desired_inventory_across_sets": 20,
            "condition_caps": {
                "NM": 8,
                "LP": 8,
                "MP": 6,
                "HP": 2,
                "DMG": 0,
            },
            "price_band_targets": {
                "low_price_max": 5,
                "mid_price_max": 20,
                "low_price_target": 8,
                "mid_price_target": 5,
                "high_price_target": 2,
            },
            "hvc_price_threshold": 100,
            "hvc_max_copies": 2,
        }

    def load_rule_settings(self):
        """Load rule settings from disk and backfill missing keys."""
        defaults = self.get_default_rule_settings()

        try:
            if os.path.exists(self.rule_settings_path):
                with open(self.rule_settings_path, 'r', encoding='utf-8') as file:
                    data = json.load(file)
                if not isinstance(data, dict):
                    return defaults

                merged = defaults.copy()
                merged.update({k: v for k, v in data.items() if k in merged})

                # Merge nested objects safely
                for nested_key in ["condition_caps", "price_band_targets"]:
                    nested_defaults = defaults[nested_key].copy()
                    loaded_nested = data.get(nested_key, {})
                    if isinstance(loaded_nested, dict):
                        nested_defaults.update(
                            {k: v for k, v in loaded_nested.items()
                             if k in nested_defaults}
                        )
                    merged[nested_key] = nested_defaults

                return merged

            self.save_rule_settings(defaults)
            return defaults

        except Exception as e:
            print(f"Failed to load rule settings: {e}")
            return defaults

    def save_rule_settings(self, settings):
        """Persist rule settings to disk."""
        try:
            os.makedirs(os.path.dirname(self.rule_settings_path), exist_ok=True)
            with open(self.rule_settings_path, 'w', encoding='utf-8') as file:
                json.dump(settings, file, indent=2)
        except Exception as e:
            raise RuntimeError(f"Could not save rule settings: {e}")

    def open_rules_settings(self):
        """Open a settings dialog for buylist rule thresholds."""
        settings_window = tk.Toplevel(self.root)
        settings_window.title("Rules Settings")
        settings_window.geometry("620x620")
        settings_window.minsize(560, 560)
        settings_window.resizable(True, True)

        title_label = tk.Label(
            settings_window,
            text="Buylist Rule Settings",
            font=("Arial", 14, "bold")
        )
        title_label.pack(anchor='w', padx=12, pady=(12, 6))

        form_frame = tk.Frame(settings_window)
        form_frame.pack(fill=tk.BOTH, expand=True, padx=12, pady=6)

        fields = [
            ("desired_inventory_per_set", "Desired inventory per card in set"),
            (
                "desired_inventory_across_sets",
                "Desired inventory per card across sets"
            ),
            ("hvc_price_threshold", "HVC price threshold"),
            ("hvc_max_copies", "HVC max copies"),
            (
                "price_band_targets.low_price_max",
                "Low price range max"
            ),
            (
                "price_band_targets.mid_price_max",
                "Mid price range max"
            ),
            (
                "price_band_targets.low_price_target",
                "Target copies for low price cards"
            ),
            (
                "price_band_targets.mid_price_target",
                "Target copies for mid price cards"
            ),
            (
                "price_band_targets.high_price_target",
                "Target copies for high price cards"
            ),
            ("condition_caps.NM", "Condition cap: NM"),
            ("condition_caps.LP", "Condition cap: LP"),
            ("condition_caps.MP", "Condition cap: MP"),
            ("condition_caps.HP", "Condition cap: HP"),
            ("condition_caps.DMG", "Condition cap: DMG"),
        ]

        entries = {}

        def get_value_from_path(path):
            current = self.rule_settings
            for part in path.split('.'):
                current = current[part]
            return current

        for row_idx, (key, label_text) in enumerate(fields):
            label = tk.Label(form_frame, text=label_text, font=("Arial", 10))
            label.grid(row=row_idx, column=0, sticky='w', pady=4)

            entry = tk.Entry(form_frame, width=12, font=("Arial", 10))
            entry.insert(0, str(get_value_from_path(key)))
            entry.grid(row=row_idx, column=1, sticky='w', padx=(8, 0), pady=4)
            entries[key] = entry

        button_frame = tk.Frame(settings_window)
        button_frame.pack(fill=tk.X, padx=12, pady=(6, 12))
        button_frame.grid_columnconfigure(0, weight=1)
        button_frame.grid_columnconfigure(1, weight=1)
        button_frame.grid_columnconfigure(2, weight=1)

        def reset_defaults():
            defaults = self.get_default_rule_settings()
            for key, entry in entries.items():
                current = defaults
                for part in key.split('.'):
                    current = current[part]
                entry.delete(0, tk.END)
                entry.insert(0, str(current))

        def save_from_form():
            try:
                updated = self.load_rule_settings()

                for key, entry in entries.items():
                    raw_value = entry.get().strip()
                    value = int(raw_value)
                    if value < 0:
                        raise ValueError(f"{key} must be 0 or greater")

                    parts = key.split('.')
                    if len(parts) == 1:
                        updated[parts[0]] = value
                    else:
                        updated[parts[0]][parts[1]] = value

                self.save_rule_settings(updated)
                self.rule_settings = updated

                messagebox.showinfo(
                    "Saved",
                    "Rule settings saved successfully."
                )
                settings_window.destroy()

            except ValueError as e:
                messagebox.showerror(
                    "Invalid Value",
                    f"Please enter whole numbers only.\n\n{e}"
                )
            except Exception as e:
                messagebox.showerror(
                    "Save Failed",
                    str(e)
                )

        reset_button = tk.Button(
            button_frame,
            text="Reset Defaults",
            command=reset_defaults,
            font=("Arial", 10),
            padx=12,
            pady=8
        )
        reset_button.grid(row=0, column=0, padx=(0, 6), sticky='ew')

        cancel_button = tk.Button(
            button_frame,
            text="Close",
            command=settings_window.destroy,
            font=("Arial", 10),
            padx=12,
            pady=8
        )
        cancel_button.grid(row=0, column=1, padx=6, sticky='ew')

        save_button = tk.Button(
            button_frame,
            text="Save",
            command=save_from_form,
            font=("Arial", 10, "bold"),
            bg="#00AA44",
            fg="white",
            padx=12,
            pady=8
        )
        save_button.grid(row=0, column=2, padx=(6, 0), sticky='ew')

        # Ensure the dialog is large enough for all controls on systems
        # with display scaling/font scaling enabled.
        settings_window.update_idletasks()
        required_width = settings_window.winfo_reqwidth() + 20
        required_height = settings_window.winfo_reqheight() + 20
        settings_window.geometry(
            f"{max(620, required_width)}x{max(620, required_height)}"
        )
    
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
        self.table_row_context = {}
        self.hide_tooltip()
        
        if not rows:
            return
        
        # Get source headers from first row
        source_headers = list(rows[0])
        headers = list(source_headers)
        
        # Find key column indices
        quantity_index = -1
        card_index = -1
        set_index = -1
        printing_index = -1
        condition_index = -1
        try:
            quantity_index = source_headers.index("Quantity")
            card_index = source_headers.index("Card")
            set_index = source_headers.index("Set")
            printing_index = source_headers.index("Printing")
            condition_index = source_headers.index("Condition")
        except ValueError:
            pass

        # Inject On Hand columns next to Quantity for reviewer visibility
        on_hand_card_col = "Inventory (All Sets)"
        on_hand_exact_col = "Inventory"
        on_hand_card_index = -1
        on_hand_exact_index = -1
        if quantity_index >= 0:
            if on_hand_card_col not in headers:
                on_hand_card_index = quantity_index + 1
                headers.insert(on_hand_card_index, on_hand_card_col)
            else:
                on_hand_card_index = headers.index(on_hand_card_col)

            if on_hand_exact_col not in headers:
                on_hand_exact_index = on_hand_card_index + 1
                headers.insert(on_hand_exact_index, on_hand_exact_col)
            else:
                on_hand_exact_index = headers.index(on_hand_exact_col)
        
        # Configure columns
        self.tree['columns'] = headers
        self.tree.column('#0', width=0, stretch=tk.NO)
        
        # Create column headings
        for header in headers:
            self.tree.column(header, anchor=tk.W, width=100)
            self.tree.heading(header, text=header, anchor=tk.W)
        
        # Insert data rows
        for i, row in enumerate(rows[1:], 1):
            display_row = list(row[:len(source_headers)])

            # Add On Hand values if Shopify inventory was checked
            on_hand_card_value = ""
            on_hand_exact_value = ""
            if card_index >= 0 and card_index < len(display_row):
                card_name = display_row[card_index]
                if card_name in self.shopify_inventory_by_card:
                    on_hand_card_value = self.shopify_inventory_by_card.get(
                        card_name,
                        0
                    )

                if (
                    set_index >= 0
                    and printing_index >= 0
                    and condition_index >= 0
                    and set_index < len(display_row)
                    and printing_index < len(display_row)
                    and condition_index < len(display_row)
                ):
                    lookup_key = (
                        f"{display_row[card_index]} "
                        f"[{display_row[set_index]}] "
                        f"({display_row[printing_index]}|"
                        f"{display_row[condition_index]})"
                    )
                    if lookup_key in self.shopify_inventory_by_lookup:
                        on_hand_exact_value = self.shopify_inventory_by_lookup.get(
                            lookup_key,
                            0
                        )

            if on_hand_card_index >= 0:
                display_row.insert(on_hand_card_index, on_hand_card_value)
            if on_hand_exact_index >= 0:
                display_row.insert(on_hand_exact_index, on_hand_exact_value)

            # Check quantity and Shopify inventory
            tags = []
            if quantity_index >= 0 and quantity_index < len(display_row):
                try:
                    csv_qty = int(display_row[quantity_index])
                    # Get card name for Shopify lookup
                    shopify_qty = 0
                    card_name = None
                    if card_index >= 0 and card_index < len(display_row):
                        card_name = display_row[card_index]
                        shopify_qty = self.shopify_inventory_by_card.get(
                            card_name,
                            -1  # Use -1 as "not searched" marker
                        )

                    # Apply highlighting logic:
                    # YELLOW: Highlight if CSV Quantity + Shopify Quantity > 5
                    if shopify_qty >= 0:  # Only if we searched
                        total_qty = csv_qty + shopify_qty
                        target = self.rule_settings.get(
                            "desired_inventory_per_set",
                            5
                        )
                        if total_qty > target:
                            tags = ["highlight_yellow"]

                except (ValueError, TypeError):
                    pass

            self.tree.insert(
                parent='',
                index='end',
                iid=i,
                values=display_row,
                tags=tags
            )

            if (
                card_index >= 0
                and set_index >= 0
                and printing_index >= 0
                and condition_index >= 0
                and card_index < len(row)
                and set_index < len(row)
                and printing_index < len(row)
                and condition_index < len(row)
            ):
                card_name = row[card_index]
                set_name = row[set_index]
                printing = row[printing_index]
                condition = row[condition_index]
                lookup_key = (
                    f"{card_name} [{set_name}] ({printing}|{condition})"
                )
                self.table_row_context[str(i)] = {
                    "card_name": card_name,
                    "set_name": set_name,
                    "printing": printing,
                    "condition": condition,
                    "lookup_key": lookup_key,
                }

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
        
        # Extract columns from CSV
        headers = self.current_data[0]
        try:
            card_index = headers.index("Card")
            set_index = headers.index("Set")
            printing_index = headers.index("Printing")
            condition_index = headers.index("Condition")
        except ValueError:
            messagebox.showerror(
                "Error",
                (
                    "Could not find required columns in CSV. "
                    "Need: Card, Set, Printing, Condition."
                )
            )
            return
        
        # Build row context for inventory checks
        row_context = []
        for row in self.current_data[1:]:
            if (
                card_index < len(row)
                and set_index < len(row)
                and printing_index < len(row)
                and condition_index < len(row)
            ):
                card_name = row[card_index].strip()
                set_name = row[set_index].strip()
                printing = row[printing_index].strip()
                condition = row[condition_index].strip()
                if card_name and set_name:
                    row_context.append({
                        "card_name": card_name,
                        "set_name": set_name,
                        "printing": printing,
                        "condition": condition,
                        "lookup_key": (
                            f"{card_name} [{set_name}] "
                            f"({printing}|{condition})"
                        ),
                        "set_lookup": f"{card_name} [{set_name}]",
                    })
        
        if not row_context:
            messagebox.showwarning(
                "No Cards",
                "No cards found in CSV."
            )
            return

        # De-duplicate by card+set to reduce API request volume
        unique_set_lookups = []
        seen = set()
        for item in row_context:
            lookup = item["set_lookup"]
            key = lookup.lower()
            if key and key not in seen:
                seen.add(key)
                unique_set_lookups.append(lookup)
        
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
            maximum=len(unique_set_lookups)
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
            start_time = time.perf_counter()

            # Check inventory for each lookup key
            self.shopify_inventory = {}
            self.shopify_inventory_by_card = {}
            self.shopify_inventory_by_lookup = {}
            self.inventory_breakdown_by_card = {}
            self.condition_breakdown_by_card = {}
            set_snapshot_by_lookup = {}
            found_count = 0
            not_found_count = 0

            for idx, set_lookup in enumerate(unique_set_lookups, 1):
                # Update progress
                progress_bar['value'] = idx
                count_label.config(
                    text=(
                        f"{idx}/{len(unique_set_lookups)} - {set_lookup}"
                    )
                )
                self.root.update()

                try:
                    card_name = set_lookup.split(" [", 1)[0]
                    set_name = set_lookup.split(" [", 1)[1].rstrip("]")

                    snapshot = shopify.get_inventory_snapshot_fast(set_lookup)
                    if snapshot:
                        set_snapshot_by_lookup[set_lookup] = snapshot
                        set_total = snapshot.get("total_inventory", 0)

                        self.shopify_inventory_by_card[card_name] = (
                            self.shopify_inventory_by_card.get(card_name, 0)
                            + set_total
                        )
                        self.inventory_breakdown_by_card.setdefault(
                            card_name,
                            []
                        ).append({
                            "set_name": set_name,
                            "qty": set_total,
                        })
                        found_count += 1
                    else:
                        set_snapshot_by_lookup[set_lookup] = None
                        # Ensure card keys are present for display
                        self.shopify_inventory_by_card.setdefault(card_name, 0)
                        not_found_count += 1
                except Exception as e:
                    # Continue on individual card errors
                    print(f"Error checking {set_lookup}: {e}")
                    card_name = set_lookup.split(" [", 1)[0]
                    set_snapshot_by_lookup[set_lookup] = None
                    self.shopify_inventory_by_card.setdefault(card_name, 0)
                    not_found_count += 1

            def match_variant_quantity(variants, printing, condition):
                """Match a variant quantity by printing and condition."""
                if not variants:
                    return 0

                p = printing.strip().lower()
                c = condition.strip().lower()
                for variant in variants:
                    title = variant.get("title", "").lower()
                    if p in title and c in title:
                        return int(variant.get("inventory_quantity", 0) or 0)
                return 0

            # Fill exact-variant quantities for each unique row lookup.
            for item in row_context:
                lookup_key = item["lookup_key"]
                if lookup_key in self.shopify_inventory_by_lookup:
                    continue

                set_lookup = item["set_lookup"]
                snapshot = set_snapshot_by_lookup.get(set_lookup)
                if snapshot:
                    qty = match_variant_quantity(
                        snapshot.get("variants", []),
                        item["printing"],
                        item["condition"],
                    )
                else:
                    qty = 0

                self.shopify_inventory_by_lookup[lookup_key] = qty

                card_name = item["card_name"]
                cond = item["condition"]
                self.condition_breakdown_by_card.setdefault(card_name, {})
                self.condition_breakdown_by_card[card_name][cond] = (
                    self.condition_breakdown_by_card[card_name].get(cond, 0)
                    + qty
                )

            # Keep backward compatibility for any existing usages
            self.shopify_inventory = dict(self.shopify_inventory_by_card)

            progress_window.destroy()

            # Refresh table display with new Shopify data
            self.display_table(self.current_data)

            # Runtime metrics for performance visibility
            elapsed_seconds = max(
                time.perf_counter() - start_time,
                0.001
            )
            unique_per_second = len(unique_set_lookups) / elapsed_seconds
            rows_per_second = len(row_context) / elapsed_seconds
            request_count = shopify.get_request_count()

            # Show summary
            messagebox.showinfo(
                "Shopify Inventory Check Complete",
                f"Checked {len(unique_set_lookups)} unique card/set lookups "
                f"from {len(row_context)} rows:\n"
                f"[FOUND] {found_count}\n"
                f"[NOT FOUND] {not_found_count}\n"
                f"[REQUESTS] {request_count}\n\n"
                f"Time: {elapsed_seconds:.2f}s\n"
                f"Unique cards/sec: {unique_per_second:.2f}\n"
                f"Rows/sec: {rows_per_second:.2f}\n\n"
                f"Rows highlighted if CSV + Shopify > "
                f"{self.rule_settings.get('desired_inventory_per_set', 5)} total"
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
