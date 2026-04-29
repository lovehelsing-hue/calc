def addera(x, y):
    return float(x) + float(y)

def subrahera(x, y):
    return float(x) - float(y)

def multi(x, y):
    return float(x) * float(y)

def divi(x, y):
    return float(x) / float(y)

while True:
    ekvation = [x for x in input("Vad är din ekvation: ").split(" ") if x != ""]
    try:
        for i in range(len(ekvation)):
            if ekvation[i] not in ["+", "-", "*", "/"]:
                float(ekvation[i])
    except ValueError:
        print("Du måste skriva mellanslag mellan varje tal och +, -, * eller /")
        continue
    break
    
svar = ekvation[0]
for i in range(len(ekvation)):
    if ekvation[i] in ["+", "-", "*", "/"]:
        if ekvation[i] == "+":
            svar = addera(svar, ekvation[i+1])
        elif ekvation[i] == "-":
            svar = subrahera(svar, ekvation[i+1])
        elif ekvation[i] == "*":
            svar = multi(svar, ekvation[i+1])
        elif ekvation[i] == "/":
            svar = divi(svar, ekvation[i+1])


print("Ditt svar är: ", svar)