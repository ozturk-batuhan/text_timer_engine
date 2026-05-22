import time
import docx

file_path= "deneme.docx"
file_object= docx.Document(file_path)

text_lines= []
for paragraph in file_object.paragraphs:
    text_lines.append(paragraph.text)

full_text= " ".join(text_lines)
words_list= full_text.split()

wpm= 150
base_delay= 60 / wpm
block_size= 2
adjusted_delay= base_delay * block_size

grouped_words= []
for i in range(0, len(words_list), block_size):
    chunk= words_list[i : i + block_size]
    combined_chunk= " ".join(chunk)
    grouped_words.append(combined_chunk)

for word_group in grouped_words:
    print(f"{word_group:<100}", end="\r")
    time.sleep(adjusted_delay)