import tkinter as tk
from tkinter import filedialog, messagebox
from pypdf import PdfWriter


def choose_pdfs():
    files = filedialog.askopenfilenames(
        title="Select PDF files to merge",
        filetypes=[("PDF files", "*.pdf")],
    )
    if not files:
        return

    pdf_listbox.delete(0, tk.END)
    for file_path in files:
        pdf_listbox.insert(tk.END, file_path)

    if not output_entry.get():
        output_entry.insert(0, "merged.pdf")


def merge_pdfs():
    pdfs = pdf_listbox.get(0, tk.END)
    if not pdfs:
        messagebox.showwarning("No files", "Please select PDF files first.")
        return

    output_path = output_entry.get().strip()
    if not output_path:
        messagebox.showwarning("Output file", "Please enter an output filename.")
        return

    if not output_path.lower().endswith(".pdf"):
        output_path += ".pdf"

    writer = PdfWriter()
    try:
        for pdf in pdfs:
            writer.append(pdf)

        with open(output_path, "wb") as output_file:
            writer.write(output_file)

    except Exception as error:
        messagebox.showerror("Merge failed", f"Unable to merge PDFs:\n{error}")
        return

    messagebox.showinfo("Merge complete", f"Merged PDF saved to:\n{output_path}")


root = tk.Tk()
root.title("PDF Merger")
root.resizable(False, False)
root.geometry("560x360")

frame = tk.Frame(root, padx=12, pady=12)
frame.pack(fill=tk.BOTH, expand=True)

select_button = tk.Button(frame, text="Choose PDF Files", width=18, command=choose_pdfs)
select_button.grid(row=0, column=0, sticky="w")

merge_button = tk.Button(frame, text="Merge PDFs", width=18, command=merge_pdfs)
merge_button.grid(row=0, column=1, sticky="e")

list_label = tk.Label(frame, text="Selected PDF files:")
list_label.grid(row=1, column=0, columnspan=2, pady=(12, 4), sticky="w")

pdf_listbox = tk.Listbox(frame, width=72, height=12)
pdf_listbox.grid(row=2, column=0, columnspan=2, pady=(0, 12), sticky="nsew")

output_label = tk.Label(frame, text="Output filename:")
output_label.grid(row=3, column=0, sticky="w")

output_entry = tk.Entry(frame, width=48)
output_entry.grid(row=3, column=1, sticky="e")

root.mainloop()