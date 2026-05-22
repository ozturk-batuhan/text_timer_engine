from tkinter import *

window= Tk()
window.title("Speed Reading Visual Prototype")
window.geometry("800x400")
window.configure(bg="#212121")

sample_text = "Software engineering is a beautiful process and building projects for your brother is amazing"
words_list = sample_text.split()

current_index= 0
wpm= 150
block_size= 2
base_delay_ms= int((60 / wpm) * 1000)
adjusted_delay_ms= base_delay_ms * block_size

grouped_chunks = []
for i in range(0, len(words_list), block_size):
    chunk = words_list[i : i + block_size]
    combined_chunk = " ".join(chunk)
    grouped_chunks.append(combined_chunk)

text_display = Text(
    window, 
    font=("Arial", 36, "bold"), 
    bg="#212121", 
    bd=0, 
    highlightthickness=0,
    height=1,
    width=30
)
text_display.pack(expand=True)

text_display.tag_configure("center", justify="center")
text_display.tag_configure("green_color", foreground="#FFFFFF")
text_display.tag_configure("white_color", foreground="#FFFFFF")

def update_word_group():
    global current_index

    if current_index < len(grouped_chunks):
        current_group = grouped_chunks[current_index]
        words_in_group = current_group.split()

        first_word = words_in_group[0]
        
        split_point = max(1, int(len(first_word) * 0.4))

        text_display.config(state=NORMAL)
        text_display.delete("1.0", END)

        text_display.insert(END, current_group, "center")

        text_display.tag_add("green_color", "1.0", f"1.{split_point}")
        text_display.tag_add("white_color", f"1.{split_point}", END)
        
        text_display.config(state=DISABLED)

        current_index += 1
        window.after(adjusted_delay_ms, update_word_group)
    else:
        text_display.config(state=NORMAL)
        text_display.delete("1.0", END)
        text_display.insert(END, "COMPLETED! 🎉", "center")
        text_display.tag_add("green_color", "1.0", END)
        text_display.config(state=DISABLED)
        current_index = 0

start_button = Button(
    window, 
    text="START CHUNKING", 
    font=("Arial", 12, "bold"), 
    bg="#4CAF50", 
    fg="white", 
    command=update_word_group,
    padx=20,
    pady=10 
)
start_button.pack(pady=50)

window.mainloop()