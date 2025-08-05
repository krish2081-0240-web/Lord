#(value="Hari"
   # check if there is vowel in value 
    #if vowel is presented print - "value has vowel"
#else print = "value has no vowel")

value = "Sandesh"

# Check if there is a vowel in the value
if any(char.lower() in 'aeiou' for char in value):
    print("value has vowel")
else:
    print("value has no vowel")





