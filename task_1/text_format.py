import textwrap as tw

text = input("Введите текст:")
width = 70

formatted_text = tw.fill(text, width=width)
print(formatted_text)
