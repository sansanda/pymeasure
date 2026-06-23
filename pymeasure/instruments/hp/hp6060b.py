#
# This file is part of the PyMeasure package.
#
# Copyright (c) 2013-2026 PyMeasure Developers
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in
# all copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
# THE SOFTWARE.
#

from pymeasure.instruments import Instrument
from pymeasure.instruments.generic_types import SCPIMixin
from pymeasure.instruments.validators import strict_discrete_set, strict_range
from enum import IntEnum, IntFlag, Enum
import logging
from pymeasure.test import expected_protocol

log = logging.getLogger(__name__)
log.addHandler(logging.NullHandler())

class HP6060B(SCPIMixin, Instrument):
    """Represents the HP6060B Electronic Load.

    .. note::
        Most command descriptions are taken from the document:
        'Programming Reference Manual HP Electronic Load Family (Part Number 06060-90005) September 1991'.
    """

    OPERATION_MODES = [
        'c', 'v', 'r', 
        'C', 'V', 'R', 
        'CURRENT', 'VOLTAGE', 'RESISTANCE',
        'Current', 'Voltage', 'Resistance',
        'curr', 'volt', 'res',
        'CURR', 'VOLT', 'RES'
        ]
    TRANSIENT_MODES = [
        'c', 'p', 't',
        'C', 'P', 'T',
        'CONTINUOUS', 'PULSE', 'TOGGLE',
        'Continuous', 'Pulse', 'Toggle',
        'cont'
        ]

    CURRENT_LOW_RANGE = 6 # Amps
    CURRENT_HIGH_RANGE = 60 # Amps
    INPUT_CURRENT_RANGES = [CURRENT_LOW_RANGE, CURRENT_HIGH_RANGE] # Amps
    INPUT_CURRENT_MIN_MAX_AT_LOW_RANGE = [0.0, 6.0] # Amps
    INPUT_CURRENT_MIN_MAX_AT_HIGH_RANGE = [0.0, 60.0] # Amps
    INPUT_VOLTAGE_MIN_MAX = [0.0, 60.0] # Volts
    INPUT_CURRENT_PROTECTION_MIN_MAX = [0.0, 61.2] # Amps
    INPUT_CURRENT_PROTECTION_DELAY_MIN_MAX = [0.0, 60.0] # Seconds 
    INPUT_CURRENT_SLEW_RATE_MIN_MAX_AT_LOW_RANGE = [100, 500000] # Amps per second
    INPUT_CURRENT_SLEW_RATE_MIN_MAX_AT_HIGH_RANGE = [1000, 5000000] # Amps per second
    INPUT_CURRENT_TRANSIENT_MIN_MAX_AT_LOW_RANGE = INPUT_CURRENT_MIN_MAX_AT_LOW_RANGE # Amps
    INPUT_CURRENT_TRANSIENT_MIN_MAX_AT_HIGH_RANGE = INPUT_CURRENT_MIN_MAX_AT_HIGH_RANGE # Amps

    def __init__(self, adapter, name="Hewlett-Packard HP6060B", **kwargs):
        super().__init__(
            adapter,
            name,
            send_end=True,
            **kwargs,
        )

    ################ CURRENT SUBSYSTEM ################

    input_current_level = Instrument.control(
        "CURR?", "CURR %.4f",
        """Control the input current level set-point in Amps (float strictly from 0 to 60).""",
        # getter device response is <NR3>. See Programming Reference Manual HP Electronic Load Family (Part Number 06060-90005) September 1991, page 3-4"
        validator=strict_range,
        values=INPUT_CURRENT_MIN_MAX_AT_HIGH_RANGE,
        get_process=lambda r: float(r)
        )

    @property
    def input_current_level_min(self):
        return float(self.ask("CURR? MIN"))

    @property
    def input_current_level_max(self):
        return float(self.ask("CURR? MAX"))

    input_current_range = Instrument.control(
        "CURR:RANG?", "CURR:RANG %.0f",
        """Control the input current range in Amps (There are two ranges: 0-6A and 0-60A).""",
        # getter device response is <NR3>. See Programming Reference Manual HP Electronic Load Family (Part Number 06060-90005) September 1991, page 3-4"
        validator=strict_discrete_set,
        values=INPUT_CURRENT_RANGES,
        get_process=lambda r: int(r)
    )

    @property
    def input_current_range_min(self):
        return float(self.ask("CURR:RANG? MIN"))

    @property
    def input_current_range_max(self):
        return float(self.ask("CURR:RANG? MAX"))
    
    input_current_protection = Instrument.control(
        "CURR:PROT?", "CURR:PROT %.4f",
        """Control the input current protection level set-point in Amps (float strictly from 0 to 60).""",
        # getter device response is <NR3>. See Programming Reference Manual HP Electronic Load Family (Part Number 06060-90005) September 1991, page 3-4"
        validator=strict_range,
        values=INPUT_CURRENT_PROTECTION_MIN_MAX,
        get_process=lambda r: float(r)
    )

    @property
    def input_current_protection_min(self):
        return float(self.ask("CURR:PROT? MIN"))

    @property
    def input_current_protection_max(self):
        return float(self.ask("CURR:PROT? MAX"))
    
    input_current_protection_delay = Instrument.control(
        "CURR:PROT:DEL?", "CURR:PROT:DEL %.4f",
        """
        Control the input current protection delay in seconds.
        Input values can be also 'MAX' or 'MIN'. 
        See Programming Reference Manual HP Electronic Load Family (Part Number 06060-90005) September 1991, page 3-4"
        """,
        # getter device response is <NR3>. See Programming Reference Manual HP Electronic Load Family (Part Number 06060-90005) September 1991, page 3-4"
        get_process=lambda r: float(r)
    )

    @property
    def input_current_protection_delay_min(self):
        return float(self.ask("CURR:PROT:DEL? MIN"))

    @property
    def input_current_protection_delay_max(self):
        return float(self.ask("CURR:PROT:DEL? MAX"))

    input_current_protection_enable = Instrument.control(
        "CURR:PROT:STAT?", "CURR:PROT:STAT %g",
        """Control the input current protection state which can be ON (1) or OFF (0).""",
        validator=strict_discrete_set,
        values={'ON': 1, 'OFF': 0},
        map_values=True,
        get_process=lambda r: int(r)
    )


    input_current_slew_rate = Instrument.control(
        "CURR:SLEW?", "CURR:SLEW %.4f",
        """
        Control the input current slew rate in Amperes per second .
        Slew rate values can be also 'MAX' or 'MIN'. 
        See Programming Reference Manual HP Electronic Load Family (Part Number 06060-90005) September 1991, page 3-4"
        """,
        # getter device response is <NR3>. See Programming Reference Manual HP Electronic Load Family (Part Number 06060-90005) September 1991, page 3-4"
        get_process=lambda r: float(r)
    )

    @property
    def input_current_slew_rate_min(self):
        return float(self.ask("CURR:SLEW? MIN"))

    @property
    def input_current_slew_rate_max(self):
        return float(self.ask("CURR:SLEW? MAX"))

    input_current_transient_level = Instrument.control(
        "CURR:TLEV?", "CURR:TLEV %.4f",
        """Control the input current transient level in Amps.""",
        get_process=lambda r: float(r)
    )

    @property
    def input_current_transient_level_min(self):
        return float(self.ask("CURR:TLEV? MIN"))

    @property
    def input_current_transient_level_max(self):
        return float(self.ask("CURR:TLEV? MAX"))

    ######### INPUT SUBSYSTEM #########

    input_enable = Instrument.control(
        "INP?", "INP %g",
        """Control the input enable state which can be ON (1) or OFF (0).""",
        validator=strict_discrete_set,
        values={'ON': 1, 'OFF': 0},
        map_values=True,
        get_process=lambda r: int(r)
    )

    @property
    def input_clear_protection(self):
        """Reset the input protection circuits."""
        self.write("INP:PROT:CLE")

    input_short = Instrument.control(
        "INP:SHOR?", "INP:SHOR %g",
        """Control the input short across electronic load input which can be ON (1) or OFF (0).""",
        validator=strict_discrete_set,
        values={'ON': 1, 'OFF': 0},
        map_values=True,
        get_process=lambda r: int(r)
    )

    ######### MEASURE #########

    measure_current = Instrument.measurement(
        "MEAS:CURR?",
        """Measure the current in the electronic load."""
    )

    measure_voltage = Instrument.measurement(
        "MEAS:VOLT?",
        """Measure the voltage in the electronic load."""
    )

    measure_power = Instrument.measurement(
        "MEAS:POW?",
        """Measure the power in the electronic load."""
    )

    ######### MODE #########
    
    mode = Instrument.control(
        "MODE?", "MODE:%s",
        """Control the mode of the electronic load which can be CURR, RES, or VOLT.""",
        set_process=lambda v: OperationMode.from_string(v).value,
        get_process=lambda r: str(r),
        cast=str
    )
    
    transient_mode = Instrument.control(
        "TRAN:MODE?", "TRAN:MODE %s",
        """Control the mode of the electronic load which can be CONTINUOUS, PULSE or TOGGLE.""",
        set_process=lambda v: TransientMode.from_string(v).value,
        get_process=lambda r: str(r),
        cast=str
    )


    ######### STATUS SUBSYSTEM #########

    standard_event_status = Instrument.measurement(
        "*ESR?",
        """
        Get the status byte and Master Summary Status bit.

        .. code-block:: python

            print(instr.standard_event_status)
            StandardEventStatusRegister.PowerOn|CommandError
        """,
        cast=int,
        get_process=lambda v: StandardEventStatusRegister(v)
    )

    status_channel_condition = Instrument.measurement(
        "STAT:CHAN:COND?",
        """Measure the channel status condition.""",
        get_process=lambda r: ChannelStatusRegister(int(r))
    )

class StandardEventStatusRegister(IntFlag):
    """Standard Event Status Register (*ESR?)."""

    #: Operation Complete.
    #: The electronic load has completed all pending operations.
    #: Programming *OPC causes this bit to be set when the electronic load
    #: completes all pending operations.
    OPERATION_COMPLETE = 1

    #: Query Error.
    #: The output queue was read when no data was present or the data in the
    #: queue was lost. Errors in the range -499 through -400 can set this bit.
    QUERY_ERROR = 4

    #: Device Dependent Error.
    #: Memory was lost, or self-test failed. Errors in the range
    #: -399 through -300 can set this bit.
    DEVICE_DEPENDENT_ERROR = 8

    #: Execution Error.
    #: A command parameter was outside the legal range or inconsistent with
    #: the electronic load's operation, or the command could not be executed
    #: due to some operating condition. Errors in the range -299 through -200
    #: can set this bit.
    EXECUTION_ERROR = 16

    #: Command Error.
    #: A syntax or semantic error has occurred or the electronic load received
    #: a <GET> within a program message. Errors in the range -199 through -100
    #: can set this bit.
    COMMAND_ERROR = 32

    #: Power On.
    #: The electronic load has been turned on or off since the last time this
    #: register was read. This bit is always set when the electronic load is
    #: turned on.
    POWER_ON = 128

class ChannelStatusRegister(IntFlag):
    """
    Channel Status Register.

    Notes
    -----
    Bits 2, 5-8, 14, and 15 are not used by the electronic load.
    """

    #: Voltage Fault.
    #: Either an overvoltage or a reverse voltage condition has occurred on a
    #: channel. When either of these conditions occur, Bit 0 is set and remains
    #: set until INP:PROT:CLE is programmed. Note that this bit reflects the
    #: active state of the Flt pin on the back of the unit.
    VOLTAGE_FAULT = 1

    #: Overcurrent.
    #: An overcurrent condition has occurred on a channel. This condition sets
    #: Bit 1 if the current exceeds 102% of the rated current, or if the current
    #: exceeds the user-programmed current protection level. If the overcurrent
    #: condition is removed, Bit 1 is cleared.
    #:
    #: However, if the user-programmed overcurrent condition persists beyond the
    #: user-programmed current protection delay time, Bit 13 is also set and the
    #: channel is turned off. In this case, Bits 1 and 13 remain set until the
    #: overcurrent condition is removed and INP:PROT:CLE is programmed.
    OVERCURRENT = 2

    #: Overpower.
    #: An overpower condition has occurred on a channel. This condition sets
    #: Bit 3 when the internal overpower protection circuit is limiting the
    #: input power. This occurs if the unit exceeds the rated power of a channel.
    #:
    #: However, if an overpower condition occurs and persists for more than
    #: 3 seconds, Bit 13 (PS bit) is also set and the channel is turned off.
    #: In this case, Bits 3 and 13 remain set until the overpower condition
    #: is removed and INP:PROT:CLE is programmed.
    OVERPOWER = 8

    #: Overtemperature.
    #: An overtemperature condition has occurred on a channel. When this occurs,
    #: both Bit 4 and Bit 13 (PS bit) are set and the channel is turned off.
    #: Bits 4 and 13 remain set until the channel (or unit) has cooled down
    #: well below the overtemperature trip point and INP:PROT:CLE is programmed.
    OVERTEMPERATURE = 16

    #: Extended Power Unavailable.
    #: This bit has no significance in later "A" version and in all "B" version
    #: electronic loads.
    EXTENDED_POWER_UNAVAILABLE = 512

    #: Unregulated Input.
    #: A channel is unregulated. This condition sets Bit 10. When the load
    #: becomes regulated, Bit 10 is cleared. Unregulated input does not occur
    #: in CV mode or in the 1 ohm range of CR mode.
    UNREGULATED_INPUT = 1024

    #: Reverse Voltage Input.
    #: A channel has a reverse voltage applied to it. When this occurs, both
    #: Bit 11 and Bit 0 (VF bit) are set. When the reverse voltage is removed,
    #: Bit 11 is cleared. However, Bit 0 remains set until INP:PROT:CLE is
    #: programmed.
    REVERSE_VOLTAGE_INPUT = 2048

    #: Overvoltage.
    #: An overvoltage condition has occurred on a channel. When this occurs,
    #: both Bit 12 and Bit 0 (VF bit) are set and the FETs are turned on as
    #: hard as possible to lower the voltage. Bits 12 and 0 remain set until
    #: the overvoltage condition is removed and INP:PROT:CLE is programmed.
    OVERVOLTAGE = 4096

    #: Protection Shutdown.
    #: A channel has turned off because of an overcurrent, overpower, or
    #: overtemperature condition. When any of these three conditions occur,
    #: Bit 13 is set and remains set until INP:PROT:CLE is programmed.
    PROTECTION_SHUTDOWN = 8192

class OperationMode(str, Enum):
    """
    Electronic load operating modes.

    Examples
    --------
    OperationMode.from_string("c")
    <OperationMode.CURRENT: 'CURR'>

    om = OperationMode.from_string("volt")
    print(om.value)
    "VOLT"
    """
    
    CURRENT = "CURR"
    RESISTANCE = "RES"
    VOLTAGE = "VOLT"

    @classmethod
    def from_string(cls, value: str) -> "OperationMode":
        """
        Convert a mode name or alias to an OperationMode.

        Parameters
        ----------
        value : str
            Accepted values are C, CURR, CURR:DC, RES, V, VOLT And VOLT:DC. 
            The returned value is the corresponding OperationMode
            (case-insensitive).

        Returns
        -------
        OperationMode
            Corresponding operation mode.
        """
        aliases = {
            "C": cls.CURRENT,
            "CURR": cls.CURRENT,
            "CURR:DC": cls.CURRENT,
            "R": cls.RESISTANCE,
            "RES": cls.RESISTANCE,
            "V": cls.VOLTAGE,
            "VOLT": cls.VOLTAGE,
            "VOLT:DC": cls.VOLTAGE,
        }

        try:
            return aliases[value.upper()]
        except KeyError:
            raise ValueError(
                f"Invalid mode '{value}'. "
                "Valid values are: C, CURR, CURR:DC, R, RES, V, VOLT, VOLT:DC."
            )

class TransientMode(str, Enum):
    """
    Electronic load operating modes.

    Examples
    --------
    TransientMode.from_string("c")
    <TransientMode.CURRENT: 'CURR'>

    tm = TransientMode.from_string("volt")
    print(tm.value)
    "VOLT"
    """
    
    CONTINUOUS = "CONT"
    PULSE = "PULS"
    TOGGLE = "TOGG"

    @classmethod
    def from_string(cls, value: str) -> "TransientMode":
        """
        Convert a transient mode name or alias to a TransientMode.

        Parameters
        ----------
        value : str
            Accepted values are C, CONT, CONTINOUS, P, PULSE, T and TOGGLE. 
            The returned value is the corresponding TransientMode
            (case-insensitive).

        Returns
        -------
        TransientMode
            Corresponding transient mode.
        """
        aliases = {
            "C": cls.CONTINUOUS,
            "CONT": cls.CONTINUOUS,
            "CONTINUOUS": cls.CONTINUOUS,
            "P": cls.PULSE,
            "PULSE": cls.PULSE,
            "T": cls.TOGGLE,
            "TOGGLE": cls.TOGGLE,
        }

        try:
            return aliases[value.upper()]
        except KeyError:
            raise ValueError(
                f"Invalid transient mode '{value}'. "
                "Valid values are: C, CONT, CONTINUOUS, P, PULSE, T, TOGGLE."
            )


Errors = {
    100: "Command error",
    101: "Invalid character",
    102: "Syntax error (unrecognized command or data type)",
    103: "Invalid separator",
    104: "Data type error",
    105: "GET not allowed",
    108: "Parameter not allowed",
    109: "Missing parameter",
    112: "Program mnemonic too long",
    113: "Undefined header",
    121: "Invalid character in number",
    123: "Numeric overflow",
    124: "Too many digits",
    128: "Numeric data not allowed",
    131: "Invalid suffix",
    138: "Suffix not allowed",
    141: "Invalid character data",
    144: "Character data too long",
    148: "Character data not allowed",
    150: "String data error",
    151: "Invalid string data",
    158: "String data not allowed",
    160: "Block data error",
    161: "Invalid block data",
    168: "Block data not allowed",
    170: "Expression error",
    171: "Invalid expression",
    178: "Expression data not allowed",
    180: "Macro error",
    181: "Invalid outside macro definition",
    183: "Invalid inside macro definition",
    220: "Execution error",
    221: "Settings conflict",
    222: "Data out of range",
    223: "Too much data",
    240: "Hardware error",
    310: "System error",
    320: "Storage fault",
    330: "Self-test failed",
    350: "Queue overflow",
    400: "Query error",
    410: "Query INTERRUPTED",
    420: "Query UNTERMINATED",
    430: "Query DEADLOCKED",
    440: "Query UNTERMINATED after indefinite response"
}