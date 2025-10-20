import tkinter as tk
from tkinter import messagebox, font
from datetime import datetime
from tkcalendar import DateEntry

class ModernTodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("✨ My Todo List")
        self.root.geometry("550x750")
        self.root.resizable(False, False)
        
        # Color scheme - Modern pastel palette
        self.bg_color = "#f5f7fa"
        self.primary_color = "#6c63ff"
        self.secondary_color = "#4834df"
        self.accent_color = "#ff6b6b"
        self.success_color = "#51cf66"
        self.card_color = "#ffffff"
        self.text_color = "#2d3436"
        self.placeholder_color = "#b2bec3"
        
        self.root.configure(bg=self.bg_color)
        
        self.tasks = []
        self.setup_ui()
    
    def setup_ui(self):
        # Header
        header_frame = tk.Frame(self.root, bg=self.primary_color, height=80)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        title_font = font.Font(family="Segoe UI", size=24, weight="bold")
        title_label = tk.Label(
            header_frame, 
            text="✨ My Todo List", 
            font=title_font,
            bg=self.primary_color,
            fg="white"
        )
        title_label.pack(pady=20)
        
        # Main container
        main_frame = tk.Frame(self.root, bg=self.bg_color)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Input section
        input_frame = tk.Frame(main_frame, bg=self.card_color, relief=tk.FLAT)
        input_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Subtle shadow effect with border
        input_frame.configure(highlightbackground="#dfe6e9", highlightthickness=1)
        
        input_label_font = font.Font(family="Segoe UI", size=10, weight="bold")
        small_label_font = font.Font(family="Segoe UI", size=9)
        
        # Task title
        input_label = tk.Label(
            input_frame,
            text="Task Title *",
            font=input_label_font,
            bg=self.card_color,
            fg=self.text_color
        )
        input_label.pack(anchor=tk.W, padx=15, pady=(15, 5))
        
        # Entry with modern styling
        entry_font = font.Font(family="Segoe UI", size=12)
        self.task_entry = tk.Entry(
            input_frame,
            font=entry_font,
            bg="#f8f9fa",
            fg=self.text_color,
            relief=tk.FLAT,
            highlightbackground=self.primary_color,
            highlightcolor=self.primary_color,
            highlightthickness=2,
            insertbackground=self.primary_color
        )
        self.task_entry.pack(fill=tk.X, padx=15, pady=(0, 10), ipady=8)
        self.task_entry.bind('<Return>', lambda e: self.add_task())
        
        # Description label
        desc_label = tk.Label(
            input_frame,
            text="Description (optional)",
            font=small_label_font,
            bg=self.card_color,
            fg=self.text_color
        )
        desc_label.pack(anchor=tk.W, padx=15, pady=(5, 5))
        
        # Description text area
        desc_frame = tk.Frame(input_frame, bg="#f8f9fa")
        desc_frame.pack(fill=tk.X, padx=15, pady=(0, 10))
        
        self.desc_text = tk.Text(
            desc_frame,
            font=font.Font(family="Segoe UI", size=10),
            bg="#f8f9fa",
            fg=self.text_color,
            relief=tk.FLAT,
            height=3,
            wrap=tk.WORD,
            highlightbackground=self.primary_color,
            highlightcolor=self.primary_color,
            highlightthickness=2,
            insertbackground=self.primary_color
        )
        self.desc_text.pack(fill=tk.BOTH, padx=2, pady=2)
        
        # Schedule section
        schedule_container = tk.Frame(input_frame, bg=self.card_color)
        schedule_container.pack(fill=tk.X, padx=15, pady=(5, 10))
        
        # Date picker
        date_frame = tk.Frame(schedule_container, bg=self.card_color)
        date_frame.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        
        date_label = tk.Label(
            date_frame,
            text="📅 Date (optional)",
            font=small_label_font,
            bg=self.card_color,
            fg=self.text_color
        )
        date_label.pack(anchor=tk.W, pady=(0, 5))
        
        try:
            self.date_entry = DateEntry(
                date_frame,
                font=font.Font(family="Segoe UI", size=10),
                background=self.primary_color,
                foreground='white',
                borderwidth=2,
                date_pattern='yyyy-mm-dd'
            )
            self.date_entry.pack(fill=tk.X, ipady=4)
            self.date_enabled = tk.BooleanVar(value=False)
            self.date_checkbox = tk.Checkbutton(
                date_frame,
                text="Enable date",
                variable=self.date_enabled,
                bg=self.card_color,
                font=font.Font(family="Segoe UI", size=8),
                activebackground=self.card_color,
                command=self.toggle_date
            )
            self.date_checkbox.pack(anchor=tk.W, pady=(2, 0))
            self.date_entry.config(state='disabled')
        except:
            # Fallback if tkcalendar is not installed
            self.date_entry = tk.Entry(
                date_frame,
                font=font.Font(family="Segoe UI", size=10),
                bg="#f8f9fa",
                fg=self.text_color,
                relief=tk.FLAT
            )
            self.date_entry.insert(0, "YYYY-MM-DD")
            self.date_entry.pack(fill=tk.X, ipady=4)
            self.date_enabled = tk.BooleanVar(value=False)
            self.date_checkbox = tk.Checkbutton(
                date_frame,
                text="Enable date",
                variable=self.date_enabled,
                bg=self.card_color,
                font=font.Font(family="Segoe UI", size=8),
                activebackground=self.card_color,
                command=self.toggle_date
            )
            self.date_checkbox.pack(anchor=tk.W, pady=(2, 0))
            self.date_entry.config(state='disabled')
        
        # Time picker
        time_frame = tk.Frame(schedule_container, bg=self.card_color)
        time_frame.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        time_label = tk.Label(
            time_frame,
            text="🕐 Time (optional) - HH:MM",
            font=small_label_font,
            bg=self.card_color,
            fg=self.text_color
        )
        time_label.pack(anchor=tk.W, pady=(0, 5))
        
        time_input_frame = tk.Frame(time_frame, bg=self.card_color)
        time_input_frame.pack(fill=tk.X)
        
        # Hour spinner
        self.hour_var = tk.StringVar(value="12")
        hour_spinbox = tk.Spinbox(
            time_input_frame,
            from_=0,
            to=23,
            textvariable=self.hour_var,
            width=3,
            font=font.Font(family="Segoe UI", size=10),
            justify=tk.CENTER,
            state='disabled'
        )
        hour_spinbox.pack(side=tk.LEFT, ipady=2)
        
        tk.Label(time_input_frame, text=":", bg=self.card_color, font=font.Font(family="Segoe UI", size=12)).pack(side=tk.LEFT, padx=2)
        
        # Minute spinner
        self.minute_var = tk.StringVar(value="00")
        minute_spinbox = tk.Spinbox(
            time_input_frame,
            from_=0,
            to=59,
            textvariable=self.minute_var,
            width=3,
            font=font.Font(family="Segoe UI", size=10),
            justify=tk.CENTER,
            state='disabled'
        )
        minute_spinbox.pack(side=tk.LEFT, ipady=2)
        
        self.time_enabled = tk.BooleanVar(value=False)
        self.time_checkbox = tk.Checkbutton(
            time_frame,
            text="Enable time",
            variable=self.time_enabled,
            bg=self.card_color,
            font=font.Font(family="Segoe UI", size=8),
            activebackground=self.card_color,
            command=self.toggle_time
        )
        self.time_checkbox.pack(anchor=tk.W, pady=(2, 0))
        
        # Store references to spinboxes
        self.hour_spinbox = hour_spinbox
        self.minute_spinbox = minute_spinbox
        
        # Buttons frame
        button_frame = tk.Frame(input_frame, bg=self.card_color)
        button_frame.pack(fill=tk.X, padx=15, pady=(0, 15))
        
        button_font = font.Font(family="Segoe UI", size=10, weight="bold")
        
        # Add button
        add_btn = tk.Button(
            button_frame,
            text="+ Add Task",
            command=self.add_task,
            bg=self.primary_color,
            fg="white",
            font=button_font,
            relief=tk.FLAT,
            cursor="hand2",
            padx=20,
            pady=8
        )
        add_btn.pack(side=tk.LEFT, padx=(0, 10))
        self.add_hover_effect(add_btn, self.primary_color, self.secondary_color)
        
        # Edit/Update button (changes based on mode)
        self.edit_btn = tk.Button(
            button_frame,
            text="✏️ Update",
            command=self.update_task,
            bg=self.success_color,
            fg="white",
            font=button_font,
            relief=tk.FLAT,
            cursor="hand2",
            padx=20,
            pady=8
        )
        self.edit_btn.pack(side=tk.LEFT, padx=(0, 10))
        self.add_hover_effect(self.edit_btn, self.success_color, "#40c057")
        
        # Delete button
        delete_btn = tk.Button(
            button_frame,
            text="🗑️ Delete",
            command=self.delete_task,
            bg=self.accent_color,
            fg="white",
            font=button_font,
            relief=tk.FLAT,
            cursor="hand2",
            padx=20,
            pady=8
        )
        delete_btn.pack(side=tk.LEFT)
        self.add_hover_effect(delete_btn, self.accent_color, "#ee5a6f")
        
        # Task list section
        list_frame = tk.Frame(main_frame, bg=self.card_color)
        list_frame.pack(fill=tk.BOTH, expand=True)
        list_frame.configure(highlightbackground="#dfe6e9", highlightthickness=1)
        
        list_header_font = font.Font(family="Segoe UI", size=11, weight="bold")
        list_header = tk.Label(
            list_frame,
            text="📋 Your Tasks",
            font=list_header_font,
            bg=self.card_color,
            fg=self.text_color
        )
        list_header.pack(anchor=tk.W, padx=15, pady=(15, 10))
        
        # Scrollbar
        scrollbar = tk.Scrollbar(list_frame, width=12)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y, padx=(0, 5), pady=(0, 15))
        
        # Listbox with modern styling
        list_font = font.Font(family="Segoe UI", size=11)
        self.task_list = tk.Listbox(
            list_frame,
            font=list_font,
            bg="#f8f9fa",
            fg=self.text_color,
            selectbackground=self.primary_color,
            selectforeground="white",
            relief=tk.FLAT,
            highlightthickness=0,
            activestyle='none',
            yscrollcommand=scrollbar.set,
            selectmode=tk.SINGLE
        )
        self.task_list.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 15), side=tk.LEFT)
        scrollbar.config(command=self.task_list.yview)
        
        # Bind selection event to populate entry field
        self.task_list.bind('<<ListboxSelect>>', self.on_task_select)
        
        # Task counter
        self.counter_label = tk.Label(
            list_frame,
            text="0 tasks",
            font=font.Font(family="Segoe UI", size=9),
            bg=self.card_color,
            fg=self.placeholder_color
        )
        self.counter_label.pack(anchor=tk.E, padx=15, pady=(0, 10))
        
        self.update_counter()
        
        # Track if we're in edit mode
        self.edit_mode = False
        self.edit_index = None
    
    def add_hover_effect(self, button, normal_color, hover_color):
        button.bind("<Enter>", lambda e: button.config(bg=hover_color))
        button.bind("<Leave>", lambda e: button.config(bg=normal_color))
    
    def toggle_date(self):
        if self.date_enabled.get():
            self.date_entry.config(state='normal')
        else:
            self.date_entry.config(state='disabled')
    
    def toggle_time(self):
        if self.time_enabled.get():
            self.hour_spinbox.config(state='normal')
            self.minute_spinbox.config(state='normal')
        else:
            self.hour_spinbox.config(state='disabled')
            self.minute_spinbox.config(state='disabled')
    
    def add_task(self):
        task = self.task_entry.get().strip()
        if task:
            if self.edit_mode:
                self.update_task()
                return
            
            description = self.desc_text.get("1.0", tk.END).strip()
            
            scheduled_date = None
            scheduled_time = None
            
            if self.date_enabled.get():
                try:
                    scheduled_date = self.date_entry.get_date().strftime("%Y-%m-%d")
                except:
                    scheduled_date = self.date_entry.get()
            
            if self.time_enabled.get():
                hour = self.hour_var.get().zfill(2)
                minute = self.minute_var.get().zfill(2)
                scheduled_time = f"{hour}:{minute}"
            
            task_obj = {
                'title': task,
                'description': description if description else None,
                'date': scheduled_date,
                'time': scheduled_time,
                'created': datetime.now().strftime("%Y-%m-%d %H:%M")
            }
            
            self.tasks.append(task_obj)
            display_text = self.format_task_display(task_obj)
            self.task_list.insert(tk.END, display_text)
            self.clear_input_fields()
            self.update_counter()
        else:
            messagebox.showwarning("Empty Task", "Please enter a task title before adding!")
    
    def format_task_display(self, task_obj):
        display = f"• {task_obj['title']}"
        
        if task_obj['date'] or task_obj['time']:
            schedule_parts = []
            if task_obj['date']:
                schedule_parts.append(f"📅 {task_obj['date']}")
            if task_obj['time']:
                schedule_parts.append(f"🕐 {task_obj['time']}")
            display += f"  [{' '.join(schedule_parts)}]"
        
        return display
    
    def clear_input_fields(self):
        self.task_entry.delete(0, tk.END)
        self.desc_text.delete("1.0", tk.END)
        self.date_enabled.set(False)
        self.time_enabled.set(False)
        self.toggle_date()
        self.toggle_time()
    
    def on_task_select(self, event):
        selected = self.task_list.curselection()
        if selected:
            index = selected[0]
            task_obj = self.tasks[index]
            
            self.task_entry.delete(0, tk.END)
            self.task_entry.insert(0, task_obj['title'])
            
            self.desc_text.delete("1.0", tk.END)
            if task_obj['description']:
                self.desc_text.insert("1.0", task_obj['description'])
            
            if task_obj['date']:
                self.date_enabled.set(True)
                self.toggle_date()
                try:
                    self.date_entry.set_date(task_obj['date'])
                except:
                    self.date_entry.delete(0, tk.END)
                    self.date_entry.insert(0, task_obj['date'])
            else:
                self.date_enabled.set(False)
                self.toggle_date()
            
            if task_obj['time']:
                self.time_enabled.set(True)
                self.toggle_time()
                time_parts = task_obj['time'].split(':')
                if len(time_parts) == 2:
                    self.hour_var.set(time_parts[0])
                    self.minute_var.set(time_parts[1])
            else:
                self.time_enabled.set(False)
                self.toggle_time()
            
            self.edit_mode = True
            self.edit_index = index
            self.edit_btn.config(text="✅ Update", bg="#20bf6b")
            self.task_entry.focus()
            self.task_entry.icursor(tk.END)
    
    def update_task(self):
        if self.edit_mode and self.edit_index is not None:
            new_task = self.task_entry.get().strip()
            if new_task:
                description = self.desc_text.get("1.0", tk.END).strip()
                
                scheduled_date = None
                scheduled_time = None
                
                if self.date_enabled.get():
                    try:
                        scheduled_date = self.date_entry.get_date().strftime("%Y-%m-%d")
                    except:
                        scheduled_date = self.date_entry.get()
                
                if self.time_enabled.get():
                    hour = self.hour_var.get().zfill(2)
                    minute = self.minute_var.get().zfill(2)
                    scheduled_time = f"{hour}:{minute}"
                
                task_obj = {
                    'title': new_task,
                    'description': description if description else None,
                    'date': scheduled_date,
                    'time': scheduled_time,
                    'created': self.tasks[self.edit_index]['created']
                }
                
                self.tasks[self.edit_index] = task_obj
                display_text = self.format_task_display(task_obj)
                self.task_list.delete(self.edit_index)
                self.task_list.insert(self.edit_index, display_text)
                self.clear_input_fields()
                self.exit_edit_mode()
                messagebox.showinfo("Success", "Task updated successfully!")
            else:
                messagebox.showwarning("Empty Task", "Please enter a task title!")
        else:
            messagebox.showwarning("No Selection", "Please select a task from the list to edit!")
    
    def exit_edit_mode(self):
        self.edit_mode = False
        self.edit_index = None
        self.edit_btn.config(text="✏️ Update", bg=self.success_color)
        self.task_list.selection_clear(0, tk.END)
    
    def delete_task(self):
        selected = self.task_list.curselection()
        if selected:
            index = selected[0]
            task_obj = self.tasks[index]
            if messagebox.askyesno("Confirm Delete", f"Delete this task?\n\n'{task_obj['title']}'"):
                self.tasks.pop(index)
                self.task_list.delete(index)
                self.update_counter()
                
                if self.edit_mode and self.edit_index == index:
                    self.clear_input_fields()
                    self.exit_edit_mode()
                
                messagebox.showinfo("Success", "Task deleted successfully!")
        else:
            messagebox.showwarning("No Selection", "Please select a task to delete!")
    
    def update_counter(self):
        count = len(self.tasks)
        task_word = "task" if count == 1 else "tasks"
        self.counter_label.config(text=f"{count} {task_word}")

if __name__ == "__main__":
    root = tk.Tk()
    app = ModernTodoApp(root)
    root.mainloop()
