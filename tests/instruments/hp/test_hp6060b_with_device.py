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

import pytest
from pymeasure.instruments.hp.hp6060b import HP6060B
from pymeasure.instruments.hp.hp6060b import OperationMode, TransientMode, ChannelStatusRegister
pytest.skip('Only work with connected hardware', allow_module_level=True)


class TestHP6060B:
    """
    Unit tests for HP6060B class.

    This test suite, needs the following setup to work properly:
        - A HP6060B device should be connected to the computer;
        - The device's address must be set in the RESOURCE constant.
        - You must set HAS_OPTION_001 according to the device's sweep/burst capability.
    """

    RESOURCE = 'GPIB0::12'
    instr = HP6060B(RESOURCE)

    @pytest.fixture
    def make_resetted_instr(self):
        self.instr.reset()
        return self.instr

    def test_factory_default_mode_of_operation(self, make_resetted_instr):
        instr = make_resetted_instr
        instr.mode = OperationMode.from_string('V')
        assert 'VOLTAGE' == instr.mode
        instr.reset()
        assert 'CURRENT' == instr.mode

    @pytest.mark.parametrize('case', HP6060B.OPERATION_MODES)
    def test_operation_modes(self, make_resetted_instr, case):
        instr = make_resetted_instr
        instr.mode = case
        assert instr.mode == OperationMode.from_string(case)

    @pytest.mark.parametrize('case', HP6060B.TRANSIENT_MODES)
    def test_transient_modes(self, make_resetted_instr, case):
        instr = make_resetted_instr
        instr.transient_mode = case
        assert instr.transient_mode == TransientMode.from_string(case)

    @pytest.mark.parametrize('case', HP6060B.INPUT_CURRENT_RANGES)
    def test_input_current_ranges(self, make_resetted_instr, case):
        instr = make_resetted_instr
        instr.input_current_range = case
        assert instr.input_current_range == case

    def test_input_current_level(self, make_resetted_instr):
        instr = make_resetted_instr
        instr.input_current_level = 12.25
        assert instr.input_current_level == 12.25

    def test_input_current_level_min_max_at_low_range(self, make_resetted_instr):
        instr = make_resetted_instr
        instr.input_current_range = HP6060B.INPUT_CURRENT_RANGES[0] # Set to low range
        assert instr.input_current_level_min == HP6060B.INPUT_CURRENT_MIN_MAX_AT_LOW_RANGE[0]
        assert instr.input_current_level_max == HP6060B.INPUT_CURRENT_MIN_MAX_AT_LOW_RANGE[1]

    def test_input_current_level_min_max_at_high_range(self, make_resetted_instr):
        instr = make_resetted_instr
        instr.input_current_range = HP6060B.INPUT_CURRENT_RANGES[1] # Set to high range
        assert instr.input_current_level_min == HP6060B.INPUT_CURRENT_MIN_MAX_AT_HIGH_RANGE[0]
        assert instr.input_current_level_max == HP6060B.INPUT_CURRENT_MIN_MAX_AT_HIGH_RANGE[1]

    def test_input_current_protection(self, make_resetted_instr):
        instr = make_resetted_instr
        instr.input_current_protection = 2.0
        assert instr.input_current_protection == 2.0

    def test_input_current_protection_min_max(self, make_resetted_instr):
        instr = make_resetted_instr
        assert instr.input_current_protection_min == HP6060B.INPUT_CURRENT_PROTECTION_MIN_MAX[0]
        assert instr.input_current_protection_max == HP6060B.INPUT_CURRENT_PROTECTION_MIN_MAX[1]

    def test_input_current_protection_delay(self, make_resetted_instr):
        instr = make_resetted_instr
        instr.input_current_protection_delay = 0.025
        assert instr.input_current_protection_delay == 0.025
    
    def test_input_current_protection_delay_min_max(self, make_resetted_instr):
        instr = make_resetted_instr
        assert instr.input_current_protection_delay_min == HP6060B.INPUT_CURRENT_PROTECTION_DELAY_MIN_MAX[0]
        assert instr.input_current_protection_delay_max == HP6060B.INPUT_CURRENT_PROTECTION_DELAY_MIN_MAX[1]

    def test_input_current_protection_enable(self, make_resetted_instr):
        instr = make_resetted_instr
        instr.input_current_protection_enable = 'ON'
        assert instr.input_current_protection_enabled == 'ON'   

    def test_input_current_slew_rate(self, make_resetted_instr):
        instr = make_resetted_instr
        instr.input_current_slew_rate = 1000
        assert instr.input_current_slew_rate == 1000

    def test_input_current_slew_rate_min_max_at_low_range(self, make_resetted_instr):
        instr = make_resetted_instr
        instr.input_current_range = HP6060B.INPUT_CURRENT_RANGES[0] # Set to low range
        assert instr.input_current_slew_rate_min == HP6060B.INPUT_CURRENT_SLEW_RATE_MIN_MAX_AT_LOW_RANGE[0]
        assert instr.input_current_slew_rate_max == HP6060B.INPUT_CURRENT_SLEW_RATE_MIN_MAX_AT_LOW_RANGE[1]
        
    def test_input_current_slew_rate_min_max_at_high_range(self, make_resetted_instr):
        instr = make_resetted_instr
        instr.input_current_range = HP6060B.INPUT_CURRENT_RANGES[1] # Set to high range
        assert instr.input_current_slew_rate_min == HP6060B.INPUT_CURRENT_SLEW_RATE_MIN_MAX_AT_HIGH_RANGE[0]
        assert instr.input_current_slew_rate_max == HP6060B.INPUT_CURRENT_SLEW_RATE_MIN_MAX_AT_HIGH_RANGE[1]

    def test_input_current_transient_level(self, make_resetted_instr):
        instr = make_resetted_instr
        instr.input_current_transient_level = 20.10
        assert instr.input_current_transient_level == 20.10

    def test_input_current_transient_level_min_max_at_low_range(self, 
                                                                make_resetted_instr):
        instr = make_resetted_instr
        instr.input_current_range = HP6060B.INPUT_CURRENT_RANGES[0] # Set to low range
        assert instr.input_current_transient_level_min == HP6060B.INPUT_CURRENT_TRANSIENT_MIN_MAX_AT_LOW_RANGE[0]
        assert instr.input_current_transient_level_max == HP6060B.INPUT_CURRENT_TRANSIENT_MIN_MAX_AT_LOW_RANGE[1]
        
    def test_input_current_transient_level_min_max_at_high_range(self, 
                                                                 make_resetted_instr):
        instr = make_resetted_instr
        instr.input_current_range = HP6060B.INPUT_CURRENT_RANGES[1] # Set to high range
        assert instr.input_current_transient_level_min == HP6060B.INPUT_CURRENT_TRANSIENT_MIN_MAX_AT_HIGH_RANGE[0]
        assert instr.input_current_transient_level_max == HP6060B.INPUT_CURRENT_TRANSIENT_MIN_MAX_AT_HIGH_RANGE[1]


    def test_input_enable(self, make_resetted_instr):
        instr = make_resetted_instr
        instr.current_level = 0.0
        instr.input_enable = 'ON'
        assert instr.input_enabled == 'ON'
        instr.input_enable = 'OFF'
        assert instr.input_enabled == 'OFF'

    def test_input_short(self, make_resetted_instr):
        instr = make_resetted_instr
        instr.input_current_range = HP6060B.INPUT_CURRENT_RANGES[0]  # Set to low range
        instr.input_short() #Equivalent to setting input_current_level to maximum value at low range
        assert instr.input_current_level == HP6060B.INPUT_CURRENT_MIN_MAX_AT_LOW_RANGE[1]
    
    def test_measure_voltage(self, make_resetted_instr):
        instr = make_resetted_instr
        instr.input_current_range = HP6060B.INPUT_CURRENT_RANGES[0]  # Set to low range
        instr.current_level = 1.0
        # with a resisitive load = 1 ohm, the voltage should be within 0.9 and 1.1 volts
        measured_voltage = instr.measure_voltage
        assert measured_voltage >= 0.95 and measured_voltage <= 1.05 # Voltage should be within the device's voltage range
    
    def test_status_channel_condition(self, make_resetted_instr):
        instr = make_resetted_instr
        status = instr.status_channel_condition
        assert isinstance(status, ChannelStatusRegister)
        assert status.value == 0
