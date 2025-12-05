def masking(string):
    new_string=""
    new_string+=string[0]
    for i in range(1,len(string)):
        if string[i]=="@":
            break
        else:
            new_string+="x"
    new_string+=string[string.index('@'):]
    return new_string
string="dassachin619@gmail.com"
print(masking(string))