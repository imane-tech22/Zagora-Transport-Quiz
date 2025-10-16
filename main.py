print('''welcome to zagora transport
let us test if you are really from zagora city''')
transport=input('which a means of transportation do you want to use : microbase or taxi or you you want to order ober?').lower()
if transport=='taxi':
    taxichoice=input('''your choice is right !
    you have 3 types of taxis : yellow , green and red 
    which one do you want to choose ?''').lower()
    if taxichoice=='yellow':
        choice=input('''your choice is available !
        do you want to pay with cash or visa ?''').lower()
        if choice=='cash':
          print('everything is okay i checked that you are from zagora city')
        elif choice=='visa':
          print('''oh , paying with visa is not available !
         that shows that you are not from zagora city!!''')
        else:
          print('invalid choice')
    elif taxichoice=='green':
        print('your choice is not available')
    elif taxichoice=='red':
        print('this is an unavailable means of transportation here in zagora city')
    else:
        print('invalid choice' )
elif transport=='microbase':
    print('you need to know how ride it first')
elif transport=='ober':
    print('Unfortunately,ober does not work currently')
else:
    print('invalid choice')
