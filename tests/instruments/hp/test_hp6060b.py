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

from pymeasure.test import expected_protocol
from pymeasure.instruments.hp.hp6060b import HP6060B, ChannelStatusRegister

def test_id():
    with expected_protocol(
        HP6060B,
        [("*IDN?", "HEWLETT-PACKARD,6060B,0,0")],
    ) as inst:
        assert inst.id == "HEWLETT-PACKARD,6060B,0,0"

######### CURRENT SUBSYSTEM TESTING #########

def test_input_current_level():
    """Verify the communication of the input current level setpoint setter/getter."""
    with expected_protocol(
            HP6060B,
            [("CURR 12.2500", None),
             ("CURR?", "23.400")],
    ) as inst:
        inst.input_current_level = 12.25
        assert inst.input_current_level == 23.400

def test_input_current_range():
    """Verify the communication of the input current range setter/getter."""
    with expected_protocol(
            HP6060B,
            [("CURR:RANG 6", None),
             ("CURR:RANG?", "60")],
    ) as inst:
        inst.input_current_range = 6
        assert inst.input_current_range == 60
        
def test_input_current_protection():
    """Verify the communication of the input current protection level setpoint setter/getter."""
    with expected_protocol(
            HP6060B,
            [("CURR:PROT 13.4000", None),
             ("CURR:PROT?", "26.4000")],
    ) as inst:
        inst.input_current_protection = 13.4
        assert inst.input_current_protection == 26.4000

def test_input_current_protecion_delay():
    """Verify the communication of the input current protection delay setter/getter."""
    with expected_protocol(
            HP6060B,
            [("CURR:PROT:DEL 0.0250", None),
             ("CURR:PROT:DEL?", "0.1000")],
    ) as inst:
        inst.input_current_protection_delay = 0.025
        assert inst.input_current_protection_delay == 0.1000
        
def test_input_current_protection_state():
    """Verify the communication of the input current protection enable setter/getter."""
    with expected_protocol(
            HP6060B,
            [("CURR:PROT:STAT 1", None),
             ("CURR:PROT:STAT?", "0")],
    ) as inst:
        inst.input_current_protection_enable = 'ON'
        assert inst.input_current_protection_enable == 'OFF'


def test_input_current_slew_rate():
    """Verify the communication of the input current slew rate setter/getter."""
    with expected_protocol(
            HP6060B,
            [("CURR:SLEW 20.0000", None),
             ("CURR:SLEW?", "5.0")],
    ) as inst:
        inst.input_current_slew_rate = 20
        assert inst.input_current_slew_rate == 5.0

def test_input_current_transient_level():
    """Verify the communication of the input current transient level setter/getter."""
    with expected_protocol(
            HP6060B,
            [("CURR:TLEV 20.0000", None),
             ("CURR:TLEV?", "5.0000")],
    ) as inst:
        inst.input_current_transient_level = 20
        assert inst.input_current_transient_level == 5.0

######### INPUT TESTING #########

def test_input_enable():
    """Verify the communication of the input enable."""
    with expected_protocol(
            HP6060B,
            [("INP 1", None),
             ("INP 0", None),
             ("INP?", 1)],
    ) as inst:
        inst.input_enable = 'ON'
        inst.input_enable = 'OFF'
        assert inst.input_enable == 'ON'

def test_input_clear_protection():
    """Verify the communication of the input clear protection."""
    with expected_protocol(
            HP6060B,
            [("INP:PROT:CLE", None)],
    ) as inst:
        inst.input_clear_protection

def test_input_short():
    """Verify the communication of the input short."""
    with expected_protocol(
            HP6060B,
            [("INP:SHOR 1", None),
             ("INP:SHOR 0", None),
             ("INP:SHOR?", 1)],
    ) as inst:
        inst.input_short = 'ON'
        inst.input_short = 'OFF'
        assert inst.input_short == 'ON'

######### MEASURE TESTING #########

def test_measure_current():
    """Verify the communication of the measure current."""
    with expected_protocol(
            HP6060B,
            [("MEAS:CURR?", "12.34")],
    ) as inst:
        assert inst.measure_current == 12.34

def test_measure_voltage():
    """Verify the communication of the measure voltage."""
    with expected_protocol(
            HP6060B,
            [("MEAS:VOLT?", "13.34")],
    ) as inst:
        assert inst.measure_voltage == 13.34

def test_measure_power():
    """Verify the communication of the measure power."""
    with expected_protocol(
            HP6060B,
            [("MEAS:POW?", "1.34")],
    ) as inst:
        assert inst.measure_power == 1.34

######### MODE TESTING #########

def test_mode():
    """Verify the communication of the mode setter/getter."""
    with expected_protocol(
            HP6060B,
            [("MODE:CURR", None),
             ("MODE:RES", None),
             ("MODE:VOLT", None),
             ("MODE:CURR", None),
             ("MODE:RES", None),
             ("MODE:VOLT", None),
             ("MODE?", "CURR")],
    ) as inst:
        inst.mode = "curr"
        inst.mode = "res"
        inst.mode = "volt"
        inst.mode = "c"
        inst.mode = "r"
        inst.mode = "v"
        assert inst.mode == "CURR"

def test_transient_mode():
    """Verify the communication of the transient mode setter/getter."""
    with expected_protocol(
            HP6060B,
            [("TRAN:MODE CONT", None),
             ("TRAN:MODE PULS", None),
             ("TRAN:MODE TOGG", None),
             ("TRAN:MODE CONT", None),
             ("TRAN:MODE PULS", None),
             ("TRAN:MODE TOGG", None),
             ("TRAN:MODE?", "CONT")],
    ) as inst:
        inst.transient_mode = "cont"
        inst.transient_mode = "pulse"
        inst.transient_mode = "toggle"
        inst.transient_mode = "c"
        inst.transient_mode = "p"
        inst.transient_mode = "t"
        assert inst.transient_mode == "CONT"

######### STATUS SUBSYSTEM TESTING #########

def test_status_channel_condition():
    """Verify the communication of the channel status channel condition getter."""
    with expected_protocol(
            HP6060B,
            [("STAT:CHAN:COND?", "1")],
    ) as inst:
        assert inst.status_channel_condition == ChannelStatusRegister(1)

def test_system_error():
    """Verify the communication of the system error getter."""
    with expected_protocol(
            HP6060B,
            [("SYST:ERR?", '0.0,No error')],
    ) as inst:
        assert inst.next_error == [0.0, "No error"]