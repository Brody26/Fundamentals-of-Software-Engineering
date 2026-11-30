text = 'Yanka Kupala State University of Grodno'
r = text.split()

for e in r:
    if len(e) >= 3:
        for i in e:
            if i.isupper():
                print(i, end = '')

