# program to display value type and memory location

# giving value to variable
no=9 #int
marks=9.99 #float
eqn=2+4j #complex
name="shreyash deshmukh" #str
player_list=["virat","abd","kl","rajat"] #list
numbers=(1,2,3,4) #tuppple
numbers_1={1,2,3,4} #set
no_with_player_name={18:"virat",17:"abd",1:"kl"} #dict
statement=True #boolean

#types display
print("***********************************************")
print("type of no is :",type(no))
print("type of marks is :",type(marks))
print("type of eqn is :",type(eqn))
print("type of name is :",type(name))
print("type of player_list is :",type(player_list))
print("type of numbers :",type(numbers))
print("type of numbers_1 is :",type(numbers_1))
print("type of no_with_player_name is :",type(no_with_player_name))
print("type of statement is :",type(statement))

# display memory location
print("***********************************************")
print("memory address of no is :",id(no))
print("memory address of marks is :",id(marks))
print("memory address of eqn is :",id(eqn))
print("memory address of name is :",id(name))
print("memory address of player_list is :",id(player_list))
print("memory address of numbers :",id(numbers))
print("memory address of numbers_1 is :",id(numbers_1))
print("memory address of no_with_player_name is :",id(no_with_player_name))
print("memory address of statement is :",id(statement))