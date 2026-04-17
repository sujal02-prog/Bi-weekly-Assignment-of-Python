#function key_value(sentence) that takes a sentence as input and returns a dictionary showing how many times each character occurs

def key_value(sentence):
    adict = {}
    
    for i in sentence:
        if i != " ":  # this ignore spaces
            if i in adict:
                adict[i] += 1
            else:
                adict[i] = 1
    
    return adict

#input sentence
sentence = input("Enter a sentence: ")
result = key_value(sentence.lower())

print(result)