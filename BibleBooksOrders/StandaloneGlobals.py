# -\*- coding: utf-8 -\*-
# SPDX-License-Identifier: MPL-2.0
#
# StandaloneGlobals.py
#
# The few parts of BibleOrgSysGlobals.py that are needed here, for when BibleOrgSys isn't installed
#
# Copyright (C) 2010-2026 Robert Hunt
# Author: Robert Hunt <Freely.Given.org+BOS@gmail.com>
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.

"""
A small stand-in for BibleOrgSysGlobals with the same names and behaviour,
    used when BibleOrgSys isn't installed (see __init__.py).
"""
import logging
from argparse import ArgumentParser, Namespace


LAST_MODIFIED_DATE = '2026-12-17' # by Claude for RJH


commandLineArguments = Namespace()
strictCheckingFlag = debugFlag = False
verbosityLevel = 2 # 0=silent, 1=quiet, 2=normal, 3=informative, 4=verbose

LEVEL_NAME_DICT = { 'Quiet':1, 'Normal':2, 'Info':3, 'Verbose':4, 'Never':5 }


def vPrint( requestedLevel:int|str, increaseLevel:bool|int, *args, **kwargs ) -> None:
    """ Verbose print: only prints if the verbosity level is high enough. """
    if isinstance( requestedLevel, str ): requestedLevel = LEVEL_NAME_DICT.get( requestedLevel, 4 )
    if verbosityLevel >= requestedLevel - int(increaseLevel):
        print( *args, **kwargs )
# end of vPrint function

def dPrint( requestedLevel:int|str, increaseLevel:bool|int, *args, **kwargs ) -> None:
    """ Debug print: like vPrint, but prints more if the debug flag is set. """
    vPrint( requestedLevel, int(increaseLevel) + int(debugFlag), *args, **kwargs )
# end of dPrint function

def fnPrint( increaseLevel:bool|int, *args, **kwargs ) -> None:
    """ Function print: for following the programme flow when debugging. """
    vPrint( 'Never', int(increaseLevel) + int(debugFlag), 'FN:', *args, **kwargs )
# end of fnPrint function


def __reportXML( message:str, logFunction ) -> bool:
    """ Log the problem (or raise an exception if we're strict checking). """
    logFunction( message )
    if strictCheckingFlag: raise ValueError( message )
    return False
# end of __reportXML function

def checkXMLNoAttributes( element, locationString ) -> bool:
    """ Give a warning if the element contains any attributes. """
    for attrib,value in element.items():
        return __reportXML( f"Unexpected {attrib!r} XML attribute ({value}) in {locationString}", logging.warning )
    return True
# end of checkXMLNoAttributes function

def checkXMLNoText( element, locationString ) -> bool:
    """ Give an error if the element text contains anything other than whitespace. """
    if element.text and element.text.strip():
        return __reportXML( f"Unexpected {element.text!r} XML element text in {locationString}", logging.error )
    return True
# end of checkXMLNoText function

def checkXMLNoTail( element, locationString ) -> bool:
    """ Give a warning if the element tail contains anything other than whitespace. """
    if element.tail and element.tail.strip():
        return __reportXML( f"Unexpected {element.tail!r} XML element tail in {locationString}", logging.warning )
    return True
# end of checkXMLNoTail function

def checkXMLNoSubelements( element, locationString ) -> bool:
    """ Give an error if the element contains any sub-elements. """
    for subelement in element:
        return __reportXML( f"Unexpected {subelement.tag!r} XML sub-element ({subelement.text}) in {locationString}", logging.error )
    return True
# end of checkXMLNoSubelements function


def setup( shortProgName:str, progVersion:str, lastModDate:str='' ) -> ArgumentParser:
    """ Returns the command line parser. """
    parser = ArgumentParser( description=f'{shortProgName} v{progVersion} {lastModDate}' )
    parser.add_argument( '--version', action='version', version=f'v{progVersion}' )
    return parser
# end of setup function

def addStandardOptionsAndProcess( parserObject:ArgumentParser, exportAvailable:bool=False ) -> None:
    """ Adds the standard options (a subset of the BibleOrgSys ones) to the parser, and processes the command line. """
    global commandLineArguments, verbosityLevel, debugFlag, strictCheckingFlag
    group = parserObject.add_mutually_exclusive_group()
    for level,(short,long) in enumerate( (('-s','--silent'), ('-q','--quiet'), ('-n','--normal'), ('-i','--informative'), ('-v','--verbose')) ):
        group.add_argument( short, long, action='store_const', dest='verbose', const=level, default=2, help=f"set verbosity level {level}" )
    parserObject.add_argument( '-d', '--debug', action='store_true', help="output even more information for the programmer/debugger" )
    parserObject.add_argument( '-c', '--strict', action='store_true', help="perform very strict checking of all input" )
    if exportAvailable: parserObject.add_argument( '-x', '--export', action='store_true', help="export the data file(s)" )
    commandLineArguments = parserObject.parse_args()
    verbosityLevel, debugFlag, strictCheckingFlag = commandLineArguments.verbose, commandLineArguments.debug, commandLineArguments.strict
# end of addStandardOptionsAndProcess function

def introduceProgram( theirName:str, theirProgramNameVersion:str, theirLastModifiedDate:str ) -> None:
    """ Display the program name and version. """
    vPrint( 'Quiet', False, theirProgramNameVersion )
# end of introduceProgram function

def closedown( cProgName:str, cProgVersion:str ) -> None:
    """ Display a finishing message. """
    vPrint( 'Normal', False, f"{cProgName} v{cProgVersion} finished." )
# end of closedown function
# end of StandaloneGlobals.py
