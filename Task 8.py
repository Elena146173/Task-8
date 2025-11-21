f1=open('text1.txt').readline()
reversed_text = f1[::-1]
with open('text2.txt', 'w') as f2:
    f2.write(reversed_text)
print("Старый файл: ")
print(f1)
print("\nНовый файл: ")
print(reversed_text)
