#this is the actual calculating
accepted_inputs=["+","-","/","*","%"] #CHANGE THIS AS YOU ADD NEW OPERATIONS. ALSO MAYBE ADD BRACKETS?

def run(stack):
    Finished=False
    current_total=None

    while not(Finished):
        immediate=stack.pop()
        print("I",immediate) #would show the format of the stack as it is ran through
        if immediate[1]=="num": #NUMBERS
            if current_total==None:
                current_total=immediate[0]
            else:
                return "ERROR Improper Usage: Number deployed after another Number with no operation"
        elif immediate[1]=="operation": #go through each operation case by case
            temp=stack.pop()
            #print("T",temp) #does same as print(immediate) but for the second layer down
            if temp[1]=="operation":
                return "ERROR Improper Usage: Two Operations running one after another."
            if immediate[0]=="+":
                current_total+=temp[0]
            elif immediate[0]=="-":
                current_total-=temp[0]
            elif immediate[0]=="/":
                current_total= current_total/temp[0]
            elif immediate[0]=="*":
                current_total*=temp[0]
            elif immediate[0]=="%":
                current_total= current_total%temp[0]
        elif immediate[1]=="end":
            Finished=True
    return current_total