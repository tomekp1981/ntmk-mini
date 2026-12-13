"""menu: Rename shuffle
"""

import nuke


def main():
    for node in nuke.selectedNodes():
        if node.Class() == 'Shuffle2':
            layername = node.knob('in1').value()
            print(layername)
            node.setName(layername + '_')