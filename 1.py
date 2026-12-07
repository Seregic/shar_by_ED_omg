def count_by_letter(words, letter):
    if len(words)>0:
        k=0
        letter1 = letter.lower()
        for i in words:
            i1 = i.lower()
            if i1[0]==letter1 :
                k+=1
        return k
    else:
        print("Список должен быть не пустым")
        return 0
def longest_word(words):
    if len(words)!=0:
        max = words[0]
        for i in words :
            if len(i)>len(max):
                max = i
        return max
    else: 
        return ""
a = ["Море", "мост", "лес", "машина", "Маяк"]
b = ["кот", "дом", "сон"]
c = []
print("Количество слов с этой буквы:",count_by_letter(a,"м"))
print("Самое длинное слово:",longest_word(a))
print("Количество слов с этой буквы:",count_by_letter(b,"с"))
print("Самое длинное слово:",longest_word(b))
print("Количество слов с этой буквы:",count_by_letter(c,"м"))
print("Самое длинное слово:",longest_word(c))