with open('sequences.0.txt', 'r') as file:
        lines2 = file.read().splitlines()

kq = {}

for j in range(len(lines2)):
        kq['{:03}'.format(j + 1)] = {'pr': lines2[j].split('\t')[0],
                                     'org': lines2[j].split('\t')[1],
                                     'l': lines2[j].split('\t')[2]}

def test(x):
    s = []
    q = 0
    for _ in x:
        if _.isdigit():
            q = int(_)
            continue
        if q == 0:
            s.append(_)
        else:
            s.append(_*q)
            q = 0
    return ''.join(s)

def sequences_test(z):

    for num, parts in kq.items():
        if z in kq[num]['l']:
            return kq[num]['org'], kq[num]['pr']
    return 'NOT FOUND', ''


def commands():
    with open('commands.0.txt', 'r') as f:
        lines = f.read().splitlines()

    kn = {}

    for i in range(len(lines)):
        kn['{:03}'.format(i + 1)] = {'op': lines[i].split('\t')[0],
                                     'args': lines[i].split('\t')[1:]}

    for num, parts in kn.items():
        args_s = test(''.join(parts['args']))

        if parts['op'] == 'search':
            if args_s != ''.join(parts['args']):
                kn[num]['args'] = args_s

        print('-'*80)
        print(num, parts['op'], ''.join(parts['args']))
        if parts['op'] == 'search':
            pr,org = sequences_test(''.join(parts['args']))
            print('organism\t\t\tprotein')
            print(f'{pr}\t{org}')

# commands()

def diff(x):
    j = []
    o = []
    count = 0
    for num, parts in kq.items():
        for q in x:
            if q in kq[num]['pr']:
                j.append(kq[num]['l'])

    for jo in j:
        for _ in jo:
            if _ != [j[1][i] for i in range(len(j[1]))]:
                count += 1
    print(count)


with open('commands.0.txt', 'r') as f:
    lines = f.read().splitlines()

kn = {}

for i in range(len(lines)):
    kn['{:03}'.format(i + 1)] = {'op': lines[i].split('\t')[0],
                                 'args': lines[i].split('\t')[1:]}

for num, parts in kn.items():
    if parts['op'] == 'diff':
        diff(parts['args'])
