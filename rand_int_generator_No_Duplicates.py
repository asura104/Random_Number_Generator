from numpy import random as R
import numpy

# No numbers repeted in Random

end = int(input("Enter Number You Want to end at :"))
num = int(input("Enter No. of element You Want in return :"))
List = []
while len(List) != num:
    r = R.randint(end+1)
    if r > 0:
        if r not in  List:
            List.append(r)
    if num > end+1:
        print(f"No. of element More than the end number")
        txt = input("Want to retry (Y/N) :")
        match txt:
            case "Y":
                end = int(input("Enter Number You Want to end at :"))
                num = int(input("Enter No. of element You Want in return :"))
            case "N":
                break
print(List)
