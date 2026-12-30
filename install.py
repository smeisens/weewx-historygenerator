# Installer for the historygenerator WeeWX extension
#
# Copyright (c) 2013-2016  Nick Dajda <nick.dajda@gmail.com>
# Modifications (c) 2026  Sigi Meisenbichler
#
# Distributed under the terms of the GNU General Public License v3

from weecfg.extension import ExtensionInstaller

#-------- extension info -----------

UPDATE_SOURCE = 'github:smeisens/weewx-historygenerator'
VERSION      = "1.0.1"
NAME         = 'historygenerator'
DESCRIPTION  = ('Colored month/year history tables and $alltime tag for Cheetah skins ' '(standalone, based on fuzzy-archer).')
AUTHOR       = "Sigi Meisenbichler"

#-------- main loader -----------

def loader():
    return HistoryGeneratorInstaller()


class HistoryGeneratorInstaller(ExtensionInstaller):
    def __init__(self):
        super(HistoryGeneratorInstaller, self).__init__(
            version=VERSION,
            name=NAME,
            description=DESCRIPTION,
            author=AUTHOR,
            files=[('bin/user', ['bin/user/historygenerator.py'])],
        )
