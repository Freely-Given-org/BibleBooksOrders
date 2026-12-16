# SPDX-License-Identifier: MPL-2.0
"""
BibleBooksOrders: the order that the books appear in various Bible publications.

    from BibleBooksOrders import BibleBookOrderSystem
    BibleBookOrderSystem( 'EuropeanBible' ).getNextBookCode( 'MAL' ) # 'MAT'

The source XML files are in sourceXML/ and the tables made from them are in derivedFormats/.
"""
from pathlib import Path

__version__ = '0.92.0'

SOURCE_XML_FOLDERPATH = Path( __file__ ).parent.resolve().joinpath( 'sourceXML/' )
DERIVED_FORMATS_FOLDERPATH = Path( __file__ ).parent.resolve().joinpath( 'derivedFormats/' )

# When we're used as part of BibleOrgSys, share its globals so that its verbosity, debug, and strict-checking
#   settings (and command line options) work here as well. Otherwise use our own small stand-in.
try: from BibleOrgSys import BibleOrgSysGlobals
except ImportError: from BibleBooksOrders import StandaloneGlobals as BibleOrgSysGlobals

from BibleBooksOrders.BibleBookOrders import BibleBookOrderSystems, BibleBookOrderSystem

__all__ = [ 'BibleBookOrderSystems', 'BibleBookOrderSystem', 'SOURCE_XML_FOLDERPATH', 'DERIVED_FORMATS_FOLDERPATH' ]
