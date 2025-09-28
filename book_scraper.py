import requests
from bs4 import BeautifulSoup
import tkinter as tk
from tkinter import messagebox, filedialog

# Function to perform web scraping
def scrape_books():
    url_or_file = url_entry.get().strip()  # Get input from user

    if not url_or_file:
        messagebox.showerror("Error", "Please enter a URL or file path.")
        return

    try:
        # Determine if it's a URL or a local file
        if url_or_file.startswith("http://") or url_or_file.startswith("https://"):
            response = requests.get(url_or_file)
            if response.status_code != 200:
                messagebox.showerror("Error", f"Failed to fetch page. Status code: {response.status_code}")
                return
            soup = BeautifulSoup(response.text, "html.parser")
        else:
            # Local HTML file
            with open(url_or_file, "r", encoding="utf-8") as f:
                soup = BeautifulSoup(f, "html.parser")

        # Find all book items
        book_items = soup.find_all('div', class_='book-item')
        if not book_items:
            messagebox.showinfo("No Books Found", "No books found. Check the HTML structure and class names.")
            return

        scraped_data = ""
        for book in book_items:
            book_name_tag = book.find('h3')
            price_tag = book.find('p', class_=False)  # Only <p> without class (price)
            description_tag = book.find('p', class_='description')

            if book_name_tag and price_tag:
                book_name = book_name_tag.text.strip()
                book_price = price_tag.text.strip()
                book_description = description_tag.text.strip() if description_tag else "No description available"

                scraped_data += f"Book Name: {book_name}\n"
                scraped_data += f"Price: {book_price}\n"
                scraped_data += f"Description: {book_description}\n"
                scraped_data += "-"*50 + "\n"

        # Display in the Text widget
        output_text.delete(1.0, tk.END)
        output_text.insert(tk.END, scraped_data)

        # Save to file
        file_path = filedialog.asksaveasfilename(defaultextension=".txt",
                                                 filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")])
        if file_path:
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(scraped_data)
            messagebox.showinfo("Success", f"Data saved to {file_path}")

    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {str(e)}")


# Tkinter UI
root = tk.Tk()
root.title("Book Scraper")

tk.Label(root, text="Enter URL or HTML file path:").grid(row=0, column=0, padx=10, pady=10)
url_entry = tk.Entry(root, width=50)
url_entry.grid(row=0, column=1, padx=10, pady=10)

scrape_button = tk.Button(root, text="Scrape Books", command=scrape_books)
scrape_button.grid(row=0, column=2, padx=10, pady=10)

output_text = tk.Text(root, wrap=tk.WORD, width=80, height=20)
output_text.grid(row=1, column=0, columnspan=3, padx=10, pady=10)

root.mainloop()
