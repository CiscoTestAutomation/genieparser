--------------------------------------------------------------------------------
                            Fix
--------------------------------------------------------------------------------
* CI
    * Removed Python 3.10 from the Ubuntu test matrix.
        * Linux wheels for pyATS 26.11 are unavailable for Python 3.10, so CI
          installed pyATS 26.9 and stopped before testing the 26.11 parser.
          See `issue #1016 <https://github.com/CiscoTestAutomation/genieparser/issues/1016>`_.
