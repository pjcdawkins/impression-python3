def str2num(size, s):

    i = 0
    n = 0
    while i < size:

        n = n | (ord(s[i]) << (i*8))
        i = i + 1

    return n

def read_word(f):

    return str2num(4, f.read(4))

def read_string(f, length = None, ending = None):

    if length == None and ending == None:

        print 'Internal: Incorrect use of the read_string function.'
        sys.exit()

    if length == None:

        # Read until one of the endings was found
        new = ''
        while 1:

            c = f.read(1)
            if not c:
                break
            elif c in ending:
                break
            else:
                new = new + c

        return new

    elif ending == None:

        # Read the number of characters specified
        return f.read(length)

    else:
        # Read the number of characters specified until an ending is encountered
        new = ''
        for i in range(length):

            c = f.read(1)
            if not c:
                break
            elif c in ending:
                break
            else:
                new = new + c

        return new

def units2pts(n):

    if type(n) == type(()):
    
        p = []
        for i in n:
            p.append(i/1000.0)
        p = tuple(p)
        
        return p
    
    else:
    
        return n/1000.0


