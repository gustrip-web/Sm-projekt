#The shunting yard algorithm, a refernece to the location where maneuvrin and recompsostion of trains took place.
#Shunting yard is a felicitous naming of the algorithm since they share core principles, the center ring of rotation in the shunting yard can be comapared to the postifx conversion.
#Where we put the diffrent terms and operator into diffrent rails (rails)
#Which we later assemble again into a complete postfix train

#The essential parts of my simple program:
#Setting the stage: Which includes some defentions needed for later functions, and the input of the expression of choice, (i dint bother puting in loop, to make it more porgrame alike, insted I put the weight of the work to refine the core mechanichs )
#The tokenizer, simply remakes expression to a list, where the digits are integers, and operators are str
#The postfix converter, is paramount to correct function, and is consequently the most techincal demanding code in my program
#The evalutaor, calcutes the postfix version, only requering attention getting the index right, and subsequently removing the elements used



priority={                   #Defining priorites of diffrent operator, to be used during the postfix sort
"+": 1,
"-": 1,
"*": 2,
"/": 2,
"^": 3,
}
leftasso ={"+","-","*","/"}

exp = input("Skriv in ett uttryck, i siffror")

def tokenizer(exp):
    tokens = []
    num = ""
    for i in exp:
        print(i)
        if i.isdigit():      # We look through every number or operator of the expression, and group them into so called token
            num += i         # In order to handle number bigger than 9 we add the str on to eachohter such as 12 -> "1"+"2" which becomes 12 when we convert it to a int
            print("kö")
            print(num)
        else:
            num =int(num)            
            tokens.append(num)
            num=""                               # reset num to be able to append following numbers
            print("je")
            if i in "+-*/^":
                b = str(i)
                tokens.append(b)
    tokens.append(int(num))                 #, adderar nummer som var sist och inte kunde adderas med följande operator, Gör om nummret som var sists som inte gjodes till integer under else staatment
    if tokens[0] == "-":               #hanter minus i början, genom att göra om det till - till 0-, så den har ett nummer att sedan ta i uträkningarna
        tokens = [0] + tokens
    return tokens

#Postfix is way of expressing math, instead of infix notion which is commonly used, postfix writes the operands after the digits, which can simplify some caluclations
def postfix(tokens):    #The goal is to reorder the expression i a list format in postfix, example [2,"+",2,"*",2] -> [2,2,2, "*", "+"]
    output=[]                #Lst that will eventually conatin the finsihed postfix format
    op = []                  #Lst temporary containg the operators
    for i in tokens:      
        if isinstance(i,int):          #If i is an integer (a digit) we save it in the outpout list, for later use
            output.append(i)
        else:                             #If it is'nt a digit, its a operator, here we sort the operator regarding its place in the orignal expression and priority
            while op:                    #Första gången while loopen nås, vid den första operatorn, så körs den inte, eftersom det inte finns något att jämföra, op[] = false utan innehåll
                top = op[-1]       #top blir det sista elementet i listan som är index -1
                if (                     #sorterar utifrån prioritet
                    priority[top] > priority[i]       #jämför den förra operatorn med den som kollas just nu (i)
                    or (
                        priority[top] == priority[i]     #if they both have the same priority, we mush execute the first operator first, since 1-2-3 = (1-2)-3 not 1-(2-3)
                        and i in leftasso       #we check if it depent on left first assicatiosn
                    )                                        
                ):                          #If the earlier if statments turned out to be true, the older operator can correclty be added to the output
                    output.append(op.pop())    #Add to output whille it remvoes the last elment from op
                else:     #If the older operator has lower priority, the current operator is added to the op, since it has to be compared to the next operator
                    break      #the orginal operator will still be added to output in the last while lopp, three lines down
            op.append(i)       #Lägger till operator i op, som b.la låter jämförandet köras om en till operator hittas
    while op:                      #As long as there is operator in op
        output.append(op.pop())     #Adds from the back of op, while it removes the simantenosluy, 2+2*2  op = ["+", "*"] * gets addaded into output first
    return output




def evalv(output):
    while (len(output))>1:
        for i in range(len(output)):
            if output[i] == "^":
                a = output[i-2]**output[i-1]
                output.pop(i-2)
                output.pop(i-2)                                 #Nice pattern  of indexes pops,
                output[i-2]=a
                break
            if output[i] == "*":
                a = output[i-1]*output[i-2]
                output.pop(i-2)
                output.pop(i-2)
                output[i-2]=a
                break
            if output[i] == "/":
                a = output[i-2]/output[i-1]
                output.pop(i-2)
                output.pop(i-2)
                output[i-2]=a
                break
            if output[i] == "-":
                a = output[i-2]-output[i-1]
                output.pop(i-2)
                output.pop(i-2)
                output[i-2]=a
                break
            if output[i] == "+":
                a = output[i-1]+output[i-2]
                output.pop(i-2)
                output.pop(i-2)
                output[i-2]=a
                break
    return output
    

#Did not use any funtion for this parts, which would look neat, but my judgement saw it as a by now redundant process to undertake

tokens = tokenizer(exp)
print(tokens)

output= (postfix(tokens))
print(output)
print(f"{evalv(output)}  hej")

# I will now move forward and try to use this expression calcultor to plot graphs