import re
import math as meth

uttryck=["+", "-", "*", "/", "^", "rot", "!", "tal", "sin", "arcsin", "cos", "arccos", "tan", "arctan", "pi", "log10", "ln", "e"]

       
def pihantering(current):
    längd = len(current) - 1
    for i in range(len(current)):
        if isinstance(current[i], list):
            pihantering(current[i])       
    i=-1
    while True:
        i += 1
        if i >= längd:
            break
        if current[i] not in uttryck and current[i+1] == str(pi):
            current[i] = multi(current[i], pi)
            längd -= 1
            del current[i+1]    
def add_token(token, current):
    if token not in uttryck:
        float(token)  # validera tal
    current.append(token)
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
    return float(y) ** (1/float(x))
def fakultet(x):
    return meth.factorial(int(x))
def sin(x):
    tal= round(meth.sin(float(x)), 10)
    if tal == -0.0:
        return 0.0
    return tal
def arcsin(x):
    tal = round(meth.asin(float(x)), 10)
    if tal == -0.0:
        return 0.0
    return tal
def cos(x):
    tal = round(meth.cos(float(x)), 10)
    if tal == -0.0:
        return 0.0
    return tal
def arccos(x):
    tal = round(meth.acos(float(x)), 10)
    if tal == -0.0:
        return 0.0
    return tal
def tan(x):
    tal = round(meth.tan(float(x)), 10)
    if tal == -0.0:
        return 0.0
    return tal
def arctan(x):
    tal = round(meth.atan(float(x)), 10)
    if tal == -0.0:
        return 0.0
    return tal
def log10(x):
    return meth.log10(float(x))
def ln(x):
    return meth.log(float(x))
def räkna(ekvation):
    längd = len(ekvation) - 1
    #Kollar först om det finns paranteser, och räknar i så fall ut det som finns i paranteserna först
    while True:
        for i in range(len(ekvation)):
            if isinstance(ekvation[i],list):
                ekvation[i] = räkna(ekvation[i])
        break

    #Räknar naturliga och tiologaritmen
    i=-1
    while True:
        i += 1
        if i >= längd:
            break
        if ekvation[i] == "log10":
            ekvation[i] = log10(ekvation[i+1])
            del ekvation[i+1]
            längd -= 1
        if ekvation[i] == "ln":
            ekvation[i] = ln(ekvation[i+1])
            del ekvation[i+1]
            längd -= 1

    #Räknar sin, cos, tan
    i=-1
    while True:
        i += 1
        if i >= längd:
            break
        if ekvation[i] == "sin":
            ekvation[i] = sin(ekvation[i+1])
            del ekvation[i+1]
            längd -= 1
        if ekvation[i] == "arcsin":
            ekvation[i] = arcsin(ekvation[i+1])
            del ekvation[i+1]
            längd -= 1
        if ekvation[i] == "cos":
            ekvation[i] = cos(ekvation[i+1])
            del ekvation[i+1]
            längd -= 1
        if ekvation[i] == "arccos":
            ekvation[i] = arccos(ekvation[i+1])
            del ekvation[i+1]
            längd -= 1
        if ekvation[i] == 'tan':
            ekvation[i] = tan(ekvation[i+1])
            del ekvation[i+1]
            längd -= 1
        if ekvation[i] == "arctan":
            ekvation[i] = arctan(ekvation[i+1])
            del ekvation[i+1]
            längd -= 1

    #Räknar fakultet
    i=-1
    while True:
        i += 1
        if i >= längd:
            break
        if ekvation[i] == "!":
            ekvation[i] = fakultet(ekvation[i+1])
            del ekvation[i+1]
            längd -= 1

    #Räknar upphöjt och roten ur
    i=-1
    while True:
        i += 1
        if i >= längd:
            break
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
    i=-1
    while True:
        i += 1
        if i >= längd:
            break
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
    i=-1
    while True:
        i += 1
        if i >= len(ekvation):
            break
        if ekvation[i] in ["+", "-"]:
            if ekvation[i] == "+":
                svar = addera(svar, ekvation[i+1])
            elif ekvation[i] == "-":
                svar = subrahera(svar, ekvation[i+1])
    return svar

print("Välkommen till kalkylatorn, för denna måste du använda +, -, *, /, ^, rot eller tal för sparat tal från tidigare ekvation")
print("För att göra roten ur skriver du först vilken rot, och sedan vilket tal du vill ta roten ur, exempelvis 2 rot 4 = kvadratro")
print("Kom ihåg att inte skriva exempelvis 2pi då detta ger fel svar. Du måste istället skriva 2 * pi")
print("Skriver du text kommer de antingen att räknas som 1 eller inte fungera")

#Programmet
tal=0
pi=3.141592653589793238462643383279502884197169399375105820974944592307816406286208998628034825342117067982148086513282306647093844609550582231725359408128481117450284102701938521105559644622948954930381964428810975665933446128475648233786783165271201909145648566923460348610454326648213393607260249141273724587006606315588174881520920962829254091715364367892590360011330530548820466521384146951941511609433057270365759591953092186117381932611793105118548074462379962749567351885752724891227938183011949129833673362440656643086021394946395224737190702179860943702770539217176293176752384674818467669405132000568127145263560827785771342757789609173637178721468440901224953430146549585371050792279689258923542019956112129021960864034418159813629774771309960518707211349999998372978049951059731732816096318595024459455346908302642522308253344685035261931188171010003137838752886587533208381420617177669147303598253490428755468731159562863882353787593751957781857780532171226806613001927876611195909216420199
e = meth.e
while True:
    tokens_raw = re.findall(
        r'e|ln|log10|arcsin|arccos|arctan|sin|cos|tan|rot|pi|\d+\.?\d*|[()+\-*/^!]|tal',
        input("Vad är din ekvation: ")
    )
    tokens = [
        str(meth.pi) if t == "pi"
        else str(tal) if t == "tal"
        else str(e) if t == "e"
        else t
        for t in tokens_raw
    ]
    try:
        stack = []
        current = []
    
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
         
        for i in range(len(current)):
            if current[i] == "!":
                int(current[i+1])
        
        for i in range(len(current)-1):
            if current[i] == "*" and current[i+1] == "*":
                current[i] = "^"
                del current[i+1]
        
        for i in range(len(current)-1):
            if current[i] in uttryck and current[i+1] in uttryck:
                int("a")
          
        pihantering(current)   
    except ValueError:
        print("Fel inmatning: kontrollera mellanslag, tal och parenteser")
        continue
    
    svar = räkna(current)
    
    print("Ditt svar är: ", svar)
    fortsätt=input("Vill du beräkna något mer?, svara Ja. Vill du först spara detta tal och sedan fortsätta, skriv spara. Allt annat räknas som ett nej").lower()
    if  fortsätt == "ja":
        continue
    elif fortsätt == "spara":
        tal = svar
        continue
    else:
        break