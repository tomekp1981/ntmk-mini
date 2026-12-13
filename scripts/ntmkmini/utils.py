import os
import re
import nuke


def getnextfilename(filename, inc=1):
    basename, ex = os.path.splitext(filename)
    tokens = basename.split('/')
    newtokens= []
    num = re.search(r'_v[0-9]+', basename)  
    if num:
        verstring = num.group()
        version = int(verstring[2:]) + 1
        newnum = '_v%0' + str(len(verstring) - 2) + 'd'
        newnum = newnum % version
        for token in tokens:
            newtokens.append(re.sub(num.group(), newnum, token)) 
        return('/'.join(newtokens) + ex)
        
        
def getprevfilename(filename):
    basename, ex = os.path.splitext(filename)
    tokens = basename.split('/')
    newtokens= []
    num = re.search(r'_v[0-9]+', basename)  
    if num:
        verstring = num.group()
        version = int(verstring[2:]) - 1
        newnum = '_v%0' + str(len(verstring) - 2) + 'd'
        newnum = newnum % version
        for token in tokens:
            newtokens.append(re.sub(num.group(), newnum, token))
        return('/'.join(newtokens) + ex)
    return None
    
    
def getnextversion(filename, inc=1):
    basename, ex = os.path.splitext(filename)
    tokens = basename.split('/')
    newtokens = []
    num = re.search(r'v[0-9]+', basename)  
    if num:
        # print(num.group(1))
        verstring = num.group()
        version = int(verstring[2:]) + inc
        newnum = 'v%0' + str(len(verstring) - 1) + 'd'
        newnum = newnum % version
        for token in tokens:
            newtokens.append(re.sub(num.group(), newnum, token))    
        return('/'.join(newtokens) + ex)
        
        
def nextversion():
    for node in [ i for i in nuke.selectedNodes() if i.Class() == 'Read' ]:
        filename = node.knob('file').value()
        val = getnextversion(filename)
        if val:
            node.knob('file').setValue(val)


def prevversion():
    for node in [ i for i in nuke.selectedNodes() if i.Class() == 'Read' ]:
        filename = node.knob('file').value()
        val = getnextversion(filename, -1)
        if val:
            node.knob('file').setValue(val)