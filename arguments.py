"""
    arguments.py    Functions for reading switches passed in sys.argv
                    and their arguments, removing them afterwards if
                    necessary.

    Created:    David Boddie (Thu 01st February 2001)

    Example:

    import sys

    # Remove the name of the program
    argv = sys.argv[1:]

    # Look for a switch called -none
    none, args = find_switch(argv, "-none")

    if none != None:
        print "Switch -none was present."
        argv = remove_switch(argv, "-none", 0)

    # Look for a switch called -many which has three following arguments
    many, args = find_switch(argv, "-many", 3)

    if many != None:
        print "Switch -many specified", args
        argv = remove_switch(argv, "-many", 3)

    sys.exit()
"""

def find_switch(l, switch, args = 0):

    j = -1

    for i in range(0, len(l)):
        if l[i] == switch:
            if args > 0:
                if i < len(l)-1:
                    # Switch was before the end
                    if args == 1:
                        return l[i], l[i+1]
                    else:
                        return l[i], l[i+1:i+1+args]
                else:
                    return l[i], None
            else:
                return l[i], None

        elif l[i][:len(switch)] == switch:
            # Switch is the first part of an item in the list then return
            # the item split into the switch and the argument. Should only
            # occur for single argument switches. 
            return l[i][:len(switch)], l[i][len(switch):]

    return None, None


def remove_switch(l, switch, args = 0):

    argv = []

    i = 0
    while i < len(l):

        if l[i] == switch:
            i = i + args + 1
        elif l[i][:len(switch)] == switch:
            i = i + args
        else:
            argv.append(l[i])
            i = i + 1

    return argv
