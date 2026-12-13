import nuke
import os


print('Setting up NTMK Mini package')
scriptdir = os.path.dirname(os.path.abspath(__file__))
nuke.pluginAddPath(scriptdir + '/scripts')
nuke.pluginAddPath(scriptdir + '/gizmos')
nuke.pluginAddPath(scriptdir + '/stamps')

