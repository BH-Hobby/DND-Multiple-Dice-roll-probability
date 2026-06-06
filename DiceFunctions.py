import numpy as np

def TwoDieDis(Die, Sides):

    Roles= []
    Probs=[]

    Min=Die
    Max=Sides*Die
    Mid=int(Max/2)
    ScenProb=1/(Sides**Die)

    print(Min)
    print(Mid)
    print(Max)

    Grad = (Sides**(Die-1))/Mid

    for i in range(1, Mid+1):
        b = i*Grad*ScenProb
        Roles.append([i+(Min-1)])
        Probs.append([b])


    for i in range(1, Mid):
        b = ((Sides**(Die-1))-(i*Grad))*ScenProb
        c = i+Mid+(Min-1)
        Roles.append([c])
        Probs.append([b])

    for i in range(0, Max-1):
        print(f"{Roles[i]} , {Probs[i]}")
    
    print(f"Sum {np.sum(Probs)}")

#-------------------------For multiple dice of same type---------------------------
def RollDisPoly(Die,Sides):

    Dice=[]
    for i in range(0, Die):

        Tdie=[]

        for k in range(0, Sides):
            if k==0:
                Tdie.append(0)
            Tdie.append(1)

        Dice.append(Tdie)

    arr=np.array(Dice)
    for i in range(0, Die):
        if i==0:
            RoleDis=np.polynomial.polynomial.polymul(arr[0], arr[1])
        elif i==(Die-1):
            break
        else:
             RoleDis=np.polynomial.polynomial.polymul(RoleDis, arr[i+1])
    
    return(RoleDis)

#--------------------------------Parce Dice ---------------------------------------

def DiceParce(String):
    Dice=[]
    String=(String).lower()

    Elements = String.split()
    Mod=""
    Modifier=[]

    for i in range(0, np.size(Elements)):

        if ("d" in Elements[i]):
            TempDie=Elements[i].split("d")
            Dice.append(list(map(int, TempDie)))

        elif("+" in Elements[i]) or ("-" in Elements[i]) or ("*" in Elements[i]) or ("/" in Elements[i]):
            Mod=Elements[i]

        elif Elements[i].isnumeric():
            if Mod=="+" or Mod=="-" or Mod=="*" or Mod=="/":
                Modifier.append(Mod+Elements[i])
            else:
                print("invalid")
        else:
            print("invalid")

    ReturnDice=[Dice, Modifier]
    return(ReturnDice)
# - e.g. "2d4 + 2d6 + 5d2 + 2 * 2"
# - [ [NumbDice,Sides] , ... ] , [Modifiers]
print(DiceParce("2d4 + 2d6 + 5d2"))

#----------------------------For Multiple Varied Dice------------------------------
def MultiDice():
    #--------------------Parce Dice--------------------
    Parce=DiceParce("2d6 + 5 * 2")

        #--------------------Polynomial att 2--------------------
    for i in range(0, len(Parce[0])):
        ReturnDie=RollDisPoly(Parce[0][i][0],Parce[0][i][1])
        if i==0:
            TotalProbDis=ReturnDie
        else:
            TotalProbDis=np.polynomial.polynomial.polymul(TotalProbDis, ReturnDie)

    #----Return [TotalProbDis, Midifiers]
    print([TotalProbDis,Parce[1]])
    return([TotalProbDis,Parce[1]])




#------------------------------------------------------------------ WIP --------------------------------------------------------------#


# for adding modifiers to single polynomials ("-" is destructive , "/" is expressed in plot)
# PolyMod = [np.poly1,modifier]
def AddModifiers(PolyMod):
    Modifiers= PolyMod[1]
    Polynomeal=PolyMod[0]
    ReturnModifier=[]

    for i in range(0, len(Modifiers)):

        # "+" adds elements-[[1X,1X2,1X3],["+2"]] to [[0,0,1X3,1X4,1X5],[""]]

        if Modifiers[i][0] == "+":
            for k in range(0, int(Modifiers[i][1:])):
                np.insert(Polynomeal, 0, 0)

        # "-" removes elements-[[1X,1X2,1X3],["-2"]] to [[1X],[""]]

        #elif Modifiers[i][0] == "-": # subtraction will be distructive with polynomeals
        #    for k in range(0, int(Modifiers[i][1:])):
        #        np.delete(Polynomeal, 0)

        elif Modifiers[i][0] == "-": # adds modifier to Return[1] - to be used in plotting
            ReturnModifier.append(Modifiers[i])

        # "*" adds "0"'s between elements-[[1X,1X2,1X3],["*2"]] to [[0,1X2,0,1X4,0,1X6],[""]]

        elif Modifiers[i][0] == "*":
            for j in range(0, np.size(Polynomeal)):
                for k in range(0, int(Modifiers[i][1:])):
                    np.insert(Polynomeal, (j*(int(Modifiers[i][1:]))+k, 0))
                    
        # "/" - adds modifier to Return[1] - to be used in plotting
        elif Modifiers[i][0] == "/": 
            ReturnModifier.append(Modifiers[i])

        else:
            print("Unsupported Modifier")
    
    # returns list[np.polynomial,("/" or "")]
    print("a")

#----Multiplys polynomials with Modifiers----
# [np.poly1,modifier] , [np.poly2,modifier]
def MultiDiceMod():
    # "+" "-" adds or removes elements

    # "*"

    # "/" - adds "*" modifier to polymultiplyer

    # returns list[np.polynomial,np.polynomial,("/" or "0")]
    print("a")



#----Calculates probabilities across multiple rounds of DnD Combat----
def Slug(plyr, nmy):
    #----Parce Player Stats----
    # e.g. hp18 dc18 hit(1d20 + 6) dmg(2d6 + 4)
    #----Parce enimy Stats----
    # e.g. hp18 dc18 hit(1d20 + 6) dmg(2d6 + 4)

    #----Parced lists for plyr & nmy----
    # plyr[hp,dc,hit[],dmg[]] , nmy[hp,dc,hit[],dmg[]]
    print("a")

def overflow():

    #--------------------Polynomial att 1--------------------
    #for i in range(0, len(Parce[0])):
    #    ReturnDie=RollDisPoly(Parce[0][i][0],Parce[0][i][1])
    #    ProbDisList=ReturnDie.tolist()
    #    print(f"ProbDisList {i} , {ProbDisList}")
    #    ProbDisarr.append(ProbDisList)
    #print(f"probDisArr , {ProbDisarr}")
    print("a")





