def addera(x, y):
    return float(x) + float(y)

def subrahera(x, y):
    return float(x) - float(y)

def multi(x, y):
    return float(x) * float(y)

def divi(x, y):
    return float(x) / float(y)

def upphöjt(x, y):
    return float(x) ** float(y)

def rot(x, y):
    return float(x) ** (1/float(y))

def räkna(ekvation):
    #Räknar upphöjt och roten ur
    längd = len(ekvation) - 1
    for i in range(längd ):
        if ekvation[i] == "^":
            ekvation[i] = upphöjt(ekvation[i-1], ekvation[i+1])
            del ekvation[i+1]
            del ekvation[i-1]
            längd -= 2
        elif ekvation[i] == "rot":
            ekvation[i] = rot(ekvation[i-1], ekvation[i+1])
            del ekvation[i+1]
            del ekvation[i-1]
            längd -= 2
  
    #Räknar multiplikation och division
    for i in range(längd ):
        if ekvation[i] == "/":
            ekvation[i] = divi(ekvation[i-1], ekvation[i+1])
            del ekvation[i+1]
            del ekvation[i-1]
            längd -= 2
        elif ekvation[i] == "*":
            ekvation[i] = multi(ekvation[i-1], ekvation[i+1])
            del ekvation[i+1]
            del ekvation[i-1]
            längd -= 2
   
    #Räknar addition och subtraktion, är sista delen  
    svar = ekvation[0]
    for i in range(len(ekvation)):
        if ekvation[i] in ["+", "-"]:
            if ekvation[i] == "+":
                svar = addera(svar, ekvation[i+1])
            elif ekvation[i] == "-":
                svar = subrahera(svar, ekvation[i+1])
    return svar


print("Välkommen till kalkylatorn, för denna måste du göra ett mellanslag mellan varje tal, +, -, *, /, ^ eller rot")
print("För att göra roten ur skriver du först talet du inuti roten, och sedan talet för vilken rot")
print("Exempelvi blir kvadratroten ur 4 = 4 rot 2")
while True:
    tokens = [x for x in input("Vad är din ekvation: ").split(" ") if x != ""]

    try:
        stack = []
        current = []

        def add_token(token, current):
            if token not in ["+", "-", "*", "/", "^", "rot"]:
                float(token)  # validera tal
            current.append(token)

        for token in tokens:

            if token == "(":
                stack.append(current)
                current = []

            elif token == ")":
                if not stack:
                    raise ValueError("För många )")
                last = stack.pop()
                last.append(current)
                current = last

            else:
                add_token(token, current)

        if stack:
            raise ValueError("Saknar )")

    except ValueError:
        print("Fel inmatning: kontrollera mellanslag, tal och parenteser")
        continue

    break
print(current)

while True:
    for i in range(len(current)):
        if isinstance(current[i],list):
            current[i] = räkna(current[i])
    break

svar = räkna(current)

            
print("Ditt svar är: ", svar)