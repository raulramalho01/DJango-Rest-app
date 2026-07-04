_name = "Tim"

print(_name, ":Hello world" + _name[1])

first_char = 'c'
try:
    print(_name.index('first_char'))
except:
    print("Substring found at: "+ _name.index('first_char'))