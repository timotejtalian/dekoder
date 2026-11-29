ec = str(input())
if len(ec) != 7:
    print('Nie')
else:
    if ec[0].isalpha() and ec[1].isalpha:
        if ec[0].isupper() and ec[1].isupper():
            if ec[2:5].isnumeric():
                if ec[5].isalpha() and ec[6].isalpha():
                    if ec[5].isupper() and ec[6].isupper():
                        print('Ano')
                    else:
                        print('Nie')
                else:
                    print('Nie')        
            else:
                print('Nie')
        else:
            print('Nie')
    else:
        print('Nie')        