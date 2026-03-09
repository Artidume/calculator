##TODO: MAKE DECIMALS WORK!

import under_the_hood as r

class Stack: #dogshit stack. useless stack. but its funny though
    def __init__(self):
        self.stack=[]
    def pop(self):
        return self.stack.pop()
    def peek(self):
        return self.stack[len(self.stack)-1]
    def push(self,Thing,type):
        self.stack.append((Thing,type))
    def isEmpty(self):
        if len(self.stack)==0:
            return True
        else:
            return False
print("----------------------------")
print(f"Current accepted operations are: {r.accepted_inputs}")
input_command=input('Input command. e.g: "2+5" >>')
s=Stack() #create the stack
#initialize a bunch of checking variables
current_num=0.0
lowest_decimal=0
Active=True
isDecimal=False

for item in input_command: # put it all onto the stack
    

    try: #figure out if the character is a number or an operation
        item = int(item)
        isNumber=True
    except:
        isNumber=False
    if item == ".":
        isDecimal=True
        print("!!")
    elif isNumber:
        if not(isDecimal):
            current_num*=10
            current_num+=item
            active=True
            print(current_num)
        else:
            print("!!!!")
            lowest_decimal+=1
            current_num+=(item/(10*lowest_decimal))
            active=False
            print(current_num)
    else:

        if active:
            s.push(current_num,"num")
            current_num=0.0
            active=False
            lowest_decimal=1
            isDecimal=False
        if item in r.accepted_inputs:
            s.push(item,"operation")


if active or s.isEmpty(): #handles pushing the final number
    s.push(current_num,"num")

s.push(0,"end") #required or it would run forever
s.stack=s.stack[::-1] #undo the reverse-polish-notation-ification

print(r.run(s.stack))