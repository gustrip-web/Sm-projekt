# göra en kalkyaltor, vars mål är att kunna hantera prioriterings regler
# I gatherd some information about some common way of appraoch and decided to use the Shunting yard algorithm
priority={
"+": 1,
"-": 1,
"*": 2,
"/": 2,
"^": 3,
}

exp = (input("????"))
split= list(exp)
nstack= []
opstack=[]
switch= 0

for i in range(len(split)):
    try:
        split[i]=int(split[i])
        nstack.append(split[i])
    except:
        opstack.append(split[i])
print(opstack, nstack)
while switch < len(opstack):
    for i in range(len(opstack)):
        try:
            if priority[opstack[i]] < priority[opstack[i+1]]:
                byte = opstack[i+1]
                opstack[i+1] = opstack[i]
                opstack[i] = byte
                
        except:
            print(opstack)
    switch += 1
print("nstack")
print(nstack)

for i in range(len(opstack)):
    numlen = len(nstack)
    print(numlen)
    if opstack[i]=="^":
        print("upphöjt")
        a = nstack[numlen-2]**(nstack[numlen-1])
        print(a, nstack[numlen-1],nstack[numlen-2])
        nstack.pop(numlen-1)
        nstack.pop(numlen-2)
        nstack.append(a)
        opstack.pop
    if opstack[i]=="*":
        print("mult")
        a = nstack[numlen-2]*(nstack[numlen-1])
        print(a, nstack[numlen-1],nstack[numlen-2])
        nstack.pop(numlen-1)
        nstack.pop(numlen-2)
        nstack.append(a)
    if opstack[i]=="/":
        print("div")
        a = nstack[numlen-2]/(nstack[numlen-1])
        print(a, nstack[numlen-1],nstack[numlen-2])
        nstack.pop(numlen-1)
        nstack.pop(numlen-2)
        nstack.append(a)
    if opstack[i]=="-":
        print("sub")
        a = nstack[numlen-2]-(nstack[numlen-1])
        print(a, nstack[numlen-1],nstack[numlen-2])
        nstack.pop(numlen-1)
        nstack.pop(numlen-2)
        nstack.append(a)
    if opstack[i]=="+":
        print("add")
        a = nstack[numlen-2]+(nstack[numlen-1])
        print(a, nstack[numlen-1],nstack[numlen-2])
        nstack.pop(numlen-1)
        nstack.pop(numlen-2)
        nstack.append(a)    

print(f"svaret är {nstack[0]}")

#the code loses some connection between operation and the assiocated numbers, which is fundamental problem. Henceforth I will tackle the conecpt agian, with less feel and more knowledge