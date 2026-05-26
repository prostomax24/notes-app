import tkinter as tk
from tkinter import messagebox
import json
import os

root = tk.Tk()
root.title("Мои заметки")
root.geometry("500x450")

notes_file = "notes.json"
notes = []

def load_notes():
    global notes
    if os.path.exists(notes_file):
        try:
            f = open(notes_file, "r", encoding="utf-8")
            notes = json.load(f)
            f.close()
        except:
            messagebox.showerror("Ошибка", "Файл повреждён")
            notes = []
    else:
        notes = [{"title": "Привет!", "content": "Дважды кликни по заметке"}]
        save_notes()

def save_notes():
    try:
        f = open(notes_file, "w", encoding="utf-8")
        json.dump(notes, f, ensure_ascii=False, indent=2)
        f.close()
    except:
        messagebox.showerror("Ошибка", "Не удалось сохранить")

def refresh_listbox():
    listbox.delete(0, tk.END)
    for note in notes:
        listbox.insert(tk.END, note["title"])

def get_selected():
    selection = listbox.curselection()
    if not selection:
        messagebox.showwarning("Внимание", "Выберите заметку")
        return None
    return selection[0]

def open_editor(is_new, index):
    editor = tk.Toplevel(root)
    if is_new:
        editor.title("Новая заметка")
    else:
        editor.title("Редактирование")
    editor.geometry("400x350")
    editor.grab_set()

    title = ""
    content = ""
    if not is_new and index is not None:
        title = notes[index]["title"]
        content = notes[index]["content"]

    label1 = tk.Label(editor, text="Заголовок:")
    label1.pack(pady=5)
    title_entry = tk.Entry(editor, width=50)
    title_entry.pack(pady=5)
    title_entry.insert(0, title)

    label2 = tk.Label(editor, text="Текст заметки:")
    label2.pack(pady=5)
    text_area = tk.Text(editor, height=12, width=50)
    text_area.pack(pady=5)
    text_area.insert("1.0", content)

    def save():
        new_title = title_entry.get().strip()
        new_content = text_area.get("1.0", tk.END).strip()

        if new_title == "":
            messagebox.showerror("Ошибка", "Введите заголовок")
            return

        if new_content == "":
            messagebox.showerror("Ошибка", "Введите текст")
            return

        if is_new:
            notes.append({"title": new_title, "content": new_content})
        else:
            notes[index] = {"title": new_title, "content": new_content}

        save_notes()
        refresh_listbox()
        editor.destroy()
        messagebox.showinfo("Успех", "Сохранено!")

    def cancel():
        if messagebox.askyesno("Отмена", "Закрыть без сохранения?"):
            editor.destroy()

    btn_save = tk.Button(editor, text="Сохранить", command=save, bg="lightgreen", width=12)
    btn_save.pack(side=tk.LEFT, padx=5, pady=10)

    btn_cancel = tk.Button(editor, text="Отмена", command=cancel, width=12)
    btn_cancel.pack(side=tk.LEFT, padx=5, pady=10)

def add_note():
    open_editor(True, None)

def edit_note(event=None):
    index = get_selected()
    if index is not None:
        open_editor(False, index)

def delete_note():
    index = get_selected()
    if index is not None:
        title = notes[index]["title"]
        answer = messagebox.askyesno("Подтверждение", 'Удалить "' + title + '"?')
        if answer:
            notes.pop(index)
            save_notes()
            refresh_listbox()
            messagebox.showinfo("Успех", "Удалено")

label_title = tk.Label(root, text="Список заметок:", font=("Arial", 12, "bold"))
label_title.pack(pady=5)

listbox = tk.Listbox(root, height=10, width=60)
listbox.pack(pady=5)

listbox.bind("<Double-Button-1>", edit_note)

frame_buttons = tk.Frame(root)
frame_buttons.pack(pady=10)

btn_add = tk.Button(frame_buttons, text="Добавить", command=add_note, bg="lightgreen", width=12)
btn_add.pack(side=tk.LEFT, padx=5)

btn_edit = tk.Button(frame_buttons, text="Редактировать", command=edit_note, width=12)
btn_edit.pack(side=tk.LEFT, padx=5)

btn_delete = tk.Button(frame_buttons, text="Удалить", command=delete_note, bg="lightcoral", width=12)
btn_delete.pack(side=tk.LEFT, padx=5)

load_notes()
refresh_listbox()

root.mainloop()
