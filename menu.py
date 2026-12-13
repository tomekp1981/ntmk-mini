import nuke
import nukescripts

nuke.pluginAddPath('./scripts')

def publish():
    mainmenu = nuke.menu("Nuke")
    ayon = mainmenu.menu("AYON")
    item = ayon.findItem("Publish...")
    if item:
        item.invoke()


mainmenu = nuke.menu("Nuke")
menu = mainmenu.addMenu("TMK")
menu.addCommand("Save next AYON version", "import ntmkmini.savenext as mod; mod.main()")
menu.addCommand("Save next AYON version and Publish", "import ntmkmini.savenext as mod; mod.main(); publish();")
menu.addCommand("Decompose", "import ntmkmini.decompose as mod; mod.main()")
menu.addCommand("Rename shuffles", "import ntmkmini.renameshuffles as mod; mod.main()")
menu.addCommand("Next version", "import ntmkmini.utils as mod; mod.nextversion()", "Ctrl+Alt+2")
menu.addCommand("Prev version", "import ntmkmini.utils as mod; mod.prevversion()", "Ctrl+Alt+1")
timers = menu.addMenu('Timers')
timers.addCommand("Start timers", "import nuke; nuke.resetPerformanceTimers(); nuke.startPerformanceTimers();")
timers.addCommand("Stop timers", "import nuke; nuke.stopPerformanceTimers();")


nuke.pluginAddPath('./viewer_lock')

# import viewer_lock
#
#
# # patch builtin method
# connect_selected_to_viewer_OLD = nukescripts.connect_selected_to_viewer
# nukescripts.connect_selected_to_viewer = viewer_lock.connect_selected_to_viewer
#
#
# def setup_menus():
#     menu = nuke.menu("Nuke")
#     viewer_menu = menu.addMenu("ViewerLock")
#     lock_menu = menu.addMenu("ViewerLock/Lock Input", index=4)
#     unlock_menu = menu.addMenu("ViewerLock/Unlock Input", index=5)
#     for i in range(10):
#         # display version of the index
#         j = i + 1
#         menu.addCommand(
#             "ViewerLock/Connect to A Side/Using Input %d" % j,
#             "viewer_lock.connect_selected_to_viewer(%d)" % i,
#             "%d" % (j % 10),
#             shortcutContext=2
#         )
#         menu.addCommand(
#             "ViewerLock/Connect to B Side/Using Input %d" % j,
#             "viewer_lock.connect_selected_to_viewer(%d)" % i,
#             "shift+%d" % (j % 10),
#             shortcutContext=2
#         )
#         # for some reason the shortcuts don't appear if using the
#         # more conventional "Alt-1" or "Shift-Alt-1", it only works
#         # if you use the "+#1" syntax.
#         menu.addCommand("ViewerLock/Lock Input/Lock Input %d" % j,
#             "viewer_lock.lock_connection(%d)" % i,
#             "#%d" % (j % 10),
#             shortcutContext=2
#         )
#         menu.addCommand(
#             "ViewerLock/Unlock Input/Unlock Input %d" % j,
#             "viewer_lock.unlock_connection(%d)" % i,
#             "+#%d" % (j % 10),
#             shortcutContext=2
#         )
#
#
# setup_menus()
