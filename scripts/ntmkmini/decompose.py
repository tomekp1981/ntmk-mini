"""menu: Compose light groups (RGBA)
"""

import nuke


def main():
    sval = [(-1, 'black', 'rgba.red'), (-1, 'black', 'rgba.green'), (-1, 'black', 'rgba.blue'), (0, 'rgba.alpha', 'rgba.alpha'), (1, 'Z.Z', 'depth.Z')]

    for node in nuke.selectedNodes():
        xpos = node.xpos()
        ypos = node.ypos()
        
        pars = node
        parm = None
        firstm = None

        ofs = 1
        step = 200
        xstep = 200
        

        for layer in nuke.layers(node):
            if not layer.startswith('light_group_'):
                continue


            shuffle = nuke.createNode('Shuffle2')
            shuffle.knob('in1').setValue(layer)
            shuffle.setName(layer + "_")
            
            shuffle.setXpos(xpos)
            shuffle.setYpos(ypos + step * ofs)
            
            

            mrg = nuke.Node('Merge')
                
            mrg.knob('operation').setValue('plus')
            mrg.setName(layer + '_MRG')
            mrg.setXpos(xpos + xstep)
            mrg.setYpos(ypos + step * ofs)

            ofs += 1
            if parm:
                mrg.setInput(0, parm)

            if not firstm:
                firstm = mrg
                step = 100
                #rootshuffle = nuke.Node('Shuffle2')
                #rootshuffle.setInput(0, node)
                #mrg.setInput(0, rootshuffle)
            mrg.setInput(1, shuffle)
            parm = mrg
            shuffle.setInput(0, pars)
            pars = shuffle

        if firstm:
            rootshuffle = nuke.Node('Shuffle2')
            rootshuffle.setInput(0, node)
            rootshuffle.setName('root')
            rootshuffle.setXpos(xpos + xstep)
            rootshuffle.setYpos(ypos + step)
            rootshuffle.knob('mappings').setValue(sval)

            firstm.setInput(0, rootshuffle)
        
