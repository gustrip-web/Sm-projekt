#The frame work for this graphwriter, will be my earlier expression calculator, combined with the use of the much reknowned turtle rendering.
#Im belive that this should be doable without any reaserch whatsoever, with testing and some intutive maths this should be doable

priority={                   #Defining priorites of diffrent operator, to be used during the postfix sort
"+": 1,
"-": 1,
"*": 2,
"/": 2,
"^": 3,
}
leftasso ={"+","-","*","/"}

exp = input("Skriv in ett uttryck, i siffror (mata in alla operatorer noga, såsom 2*x)")   #t.ex. x^2-2*x  är en perfekt jämförtelse term

def tokenizer(exp):
    tokens = []
    num = ""
    for i in exp:
        if i.isdigit():      # We look through every number or operator of the expression, and group them into so called token
            num += i         # In order to handle number bigger than 9 we add the str on to eachohter such as 12 -> "1"+"2" which becomes 12 when we convert it to a int
        else:
            num =int(num)            
            tokens.append(num)
            num=""                               # reset num to be able to append following numbers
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
                output.pop(i-2)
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


#To adjust the Shuting yard to handle x, and making it run multiple times, with the calcuatlions of a whole lot of x values
def xreplecer(exp, i):         
    for m in range(len(exp)):          
        exp= exp.replace("x", str(i))          #Ersätter till nummer i str, för det här delen kommer innan tokenizerna
    return exp
points= []     #To just save the y coordinates, then i just use the index as x

defentionsmängd = int(input("Hur många x värdn vill du undersöka"))


# En kombinerade funktion som beräknar värdet på uttrycket upp till det valda defentionsvärdet

def tangledup(exp):       
    for i in range(defentionsmängd):   #Kollar igenom hela funktionen för x värden
        rexp=xreplecer(exp, i)   #Har argumentet i som kollar på vilken iterationen vi är på nu, och ger x det värdet, det kör att vi beräknar alla värden på y för mängden på x
        token=tokenizer(rexp)    
        output= postfix(token)
        y=evalv(output)

        points.append(y[0])     #Lägger till y värdet till en lista, [0] behövdes eftersom evalv returnerar en lista..
    return points

points = (tangledup(exp))

import turtle


def turtleplot(points):
    t = turtle.Turtle()   #Setup
    s = turtle.Screen()
    t.speed(0)
    t.showturtle()
    t.pendown()
    

    max = points[-1]        #Takes a look at the last value to scale, it would be more secure looking at the maxium value of the points, to cover "capricous" functions
    if points[-1]  < 0:
        max = -max                  #Fixes a problem where the scale factor got negativ, making negativ function like -2*x go uppwards in turtle
    scale = 200/max
    xscale= 200/defentionsmängd
    t.goto(300,0)
    t.goto(-300,0)    # Måla axlar
    t.goto(0,0)
    t.goto(0,300)
    t.goto(0,-300)



    t.penup()        #Måla x vid x-axlen
    t.goto(245,-5)
    t.pendown()
    t.goto(255,-25)
    t.goto(250,-12.5)
    t.goto(255,-5)
    t.goto(245,-25)
    t.penup()

    t.goto(-20,240)
    t.pendown()           #Rita ett y...
    t.goto(-10,260)
    t.goto(-15,252)
    t.goto(-20,260)
    t.penup()

    for i in range(len(points)):       #KOllar igenom alla y värden i points, och plottar dem
        t.goto(i*xscale,points[i]*scale) 
        t.dot(5)   #Lite konstig ording här, men den här gäller bara när for loopen körts en gång redan, och drar alltså ett sträck till nästa datapunkt
        t.penup()
        t.goto(i*xscale-5,points[i]*scale+20)     #Postion för start av ovan tecken
        t.pendown()
        print(points[i-1])
        print(points[i])
        if i != 0:            #Så det inte blir ett tecken på den första punkten, eftersom den inte jämförs egentligen
            if points[i] > points[i-1]:                # Ritar ett plus om funktion växt sedan förra värdet,
                t.goto(i*xscale+5,points[i]*scale+20)   #Främst för det ge lite mer infromation, eftersom det är glest på axel stämplar osv
                t.goto(i*xscale,points[i]*scale+20)
                t.goto(i*xscale,points[i]*scale+25)
                t.goto(i*xscale,points[i]*scale+15)
            if points[i] < points[i-1]:               #Ritar ett subraktionstecken
                t.goto(i*xscale+5,points[i]*scale+20)
            if points[i] == points[i-1]:                 #Gör ett lika med tecken om de är samma
                t.goto(i*xscale+5,points[i]*scale+20)
                t.penup()  
                t.goto(i*xscale+5,points[i]*scale+23)
                t.pendown()
                t.goto(i*xscale-6,points[i]*scale+23)
                                                        #Nåt jag märkt är att korditnaer som borde bara symmetriska, inte riktigt blir det
                                                        #Det är antligen för turtle fönrets inte rikigt har lika många kordintaer i båda dimensionerna, eller nåt med min egna skalning

        t.penup()
        t.goto(i*xscale,points[i]*scale)         #Går tillbaka till kordinat positionen 
        t.pendown()       #Så nästa iteration kommer ett linje dras till nästa punkt
        
    t.hideturtle()
    s.exitonclick()            #Avsluta turtle
turtleplot(points)

#Begärnsingar, hanterar inte negativa x värden, hanterar inte negativa x med exponen, såsom x^2-x^3, funkar ej, om man undersöker många x värden, blir + - tecknera ihopsatta
#Kräver  tydlig inmatning, t.ex. 2*x inte 2x, eller till och med 0-2*x för negativa i böjran
#Finns många sätt a vidare utveckla grafritare, men det är en drag när man använder fuing turtle
#Nåt jag själv borde gjort bättre, och som jag vet att jag är allmänt dålig på är fler funktioner, som kommer göra mer avancerade program tydligare och mer pedgagiska för en utomstående