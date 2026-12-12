# CHIRP module for the TYT TH-UV99 (UV-99)
# Developer: trakiadigital.com
#
# Builds on CHIRP's th_uv88.py driver:
#   Initial radio protocol decode, channels and memory layout
#   by James Berry <james@coppermoth.com>, Summer 2020
#   Additional configuration and help, Jim Unroe <rock.unroe@gmail.com>
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 2 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.

from chirp import bitwise, directory
from chirp.drivers import th_uv88
from chirp.settings import RadioSettingGroup, RadioSetting, \
    RadioSettingValueBoolean, RadioSettingValueList, \
    RadioSettingValueString, RadioSettingValueInteger, \
    RadioSettingValueFloat, RadioSettings

# Unlike the TH-UV88, the side keys live at 0x1160, where the TH-UV88
# keeps a copy of the intro text.
UV99_SETTINGS = """
#seekto 0x1160;
struct {
  u8 sideKey2:4,
     sideKey1:4;
  u8 sideKey2_long:4,
     sideKey1_long:4;
  u8 unknown1[10];
  u8 unknown2:4,
     sqlLevel:4;
  u8 beep:1,
     unknown3:2,
     introScreen:2,
     unknown4:2,
     txChSelect:1;
  u8 unknown5:4,
     tot:4;
  u8 unknown6:1,
     roger:1,
     unknown7:2,
     endToneElim:2,
     unknown8:2;
  u8 scanType:2,
     disMode:2,
     ledMode:4;
  u8 unknown9[3];
  u8 swAudio:1,
     radioMoni:1,
     keylock:1,
     dualWait:1,
     unknown10:1,
     light:3;
  u8 voxSw:1,
     voxDelay:4,
     voxLevel:3;
  u8 unknown11:4,
     saveMode:2,
     keyMode:2;
  u8 unknown12[9];          // pads to 0x1180, where MEM_FORMAT_PT2 starts
} basicsettings;
"""

SIDE_KEYS = ["None", "VOX", "Dual Wait", "Scan", "Moni", "1750 Tone",
             "Flashlight", "Power Level", "Alarm", "Noise Cancellation",
             "Temp Monitor", "FM Radio", "Talk Around", "Frequency Reverse"]

# (field, label, options); options of None means an on/off setting
BASIC = [
    ("txChSelect", "Priority Transmit", ["Last Channel", "Main Channel"]),
    ("sqlLevel", "Squelch Level", ["OFF"] + [str(x) for x in range(1, 10)]),
    ("dualWait", "Dual Wait/Standby", None),
    ("ledMode", "LED Display Mode",
     ["Off", "On", "5s", "10s", "15s", "20s", "25s", "30s"]),
    ("light", "Background Light Color", [str(x) for x in range(1, 8)]),
    ("beep", "Keypad Beep", None),
    ("tot", "Transmission Time-out Timer",
     ["Off"] + ["%i seconds" % x for x in range(30, 300, 30)]),
    ("voxSw", "Vox Switch", None),
    ("roger", "Roger Beep", None),
    ("saveMode", "Battery Save Mode", ["Off", "1:1", "1:2", "1:4"]),
    ("scanType", "Scan Type", ["TO", "CO", "SE"]),
    ("keylock", "Auto Key Lock", None),
    ("swAudio", "Voice Prompts", None),
    ("introScreen", "Intro Screen",
     ["Off", "Voltage", "Character String", "Startup Logo"]),
    ("keyMode", "Key Lock Mode", ["ALL", "PTT", "KEY", "Key & Side Key"]),
    ("disMode", "Display Mode", ["Frequency", "Channel #", "Name"]),
    ("radioMoni", "Radio Monitor", None),
]

ADVANCED = [
    ("endToneElim", "End Tone Elim", ["Frequency", "120", "180", "240"]),
    ("voxDelay", "VOX Delay", ["%.1fS" % (x / 2) for x in range(1, 11)]),
    ("sideKey1", "Side Key 1", SIDE_KEYS),
    ("sideKey1_long", "Side Key 1 Long", SIDE_KEYS),
    ("sideKey2", "Side Key 2", SIDE_KEYS),
    ("sideKey2_long", "Side Key 2 Long", SIDE_KEYS),
]

WORKMODE = [
    ("vfomrmode", "VFO/MR Mode", ["Frequency", "Channel"]),
    ("vfomrmodeb", "VFO/MR Mode B", ["Frequency", "Channel"]),
    ("ab", "A/B Select", ["B", "A"]),
]


def _add_settings(group, struct, obj, table):
    for field, label, options in table:
        raw = int(getattr(obj, field))
        if options is None:
            value = RadioSettingValueBoolean(bool(raw))
        else:
            # Keep values we do not know, instead of failing to open
            options = options + ["Unknown %i" % x
                                 for x in range(len(options), raw + 1)]
            value = RadioSettingValueList(options, current_index=raw)
        group.append(RadioSetting("%s.%s" % (struct, field), label, value))


def _intro_text(raw):
    text = "".join(chr(int(c)) for c in raw)
    return text.replace("\x00", " ").rstrip()


@directory.register
class THUV99Radio(th_uv88.THUV88Radio):
    """TYT TH-UV99"""
    VENDOR = "TYT"
    MODEL = "TH-UV99"

    _magic0 = b"\xFE\xFE\xEE\xEF\xE0" + b"UV99" + b"\xFD"
    _magic2 = b"\xFE\xFE\xEE\xEF\xE2" + b"UV99" + b"\xFD"
    _magic3 = b"\xFE\xFE\xEE\xEF\xE3" + b"UV99" + b"\xFD"
    _magic5 = b"\xFE\xFE\xEE\xEF\xE5" + b"UV99" + b"\xFD"
    _fingerprint = b"\xFE\xFE\xEF\xEE\xE1" + b"UV99"

    def process_mmap(self):
        self._memobj = bitwise.parse(
            th_uv88.MEM_FORMAT + UV99_SETTINGS + th_uv88.MEM_FORMAT_PT2,
            self._mmap)

    def _get_memory(self, mem, _mem, _name):
        mem = super()._get_memory(mem, _mem, _name)
        # This model only has scramble on/off, not the TH-UV88's 8 codes
        extra = RadioSettingGroup("extra", "Extra")
        for setting in mem.extra:
            if setting.get_name() == "scramble":
                setting = RadioSetting(
                    "scramble", "Scramble",
                    RadioSettingValueBoolean(int(_mem.scramble) == 1))
            extra.append(setting)
        mem.extra = extra
        return mem

    def get_settings(self):
        mem = self._memobj

        basic = RadioSettingGroup("basic", "Basic Settings")
        _add_settings(basic, "basicsettings", mem.basicsettings, BASIC)
        basic.append(RadioSetting(
            "basicsettings.voxLevel", "Vox Level",
            RadioSettingValueInteger(
                1, 8, int(mem.basicsettings.voxLevel) + 1)))

        advanced = RadioSettingGroup("advanced", "Advanced Settings")
        _add_settings(advanced, "basicsettings", mem.basicsettings, ADVANCED)
        for field, label in (("name1", "Intro Line 1"),
                             ("name2", "Intro Line 2")):
            value = RadioSettingValueString(
                0, 16, _intro_text(getattr(mem.openradioname, field)))
            # The 16th character is not displayed correctly
            value.set_validate_callback(lambda v: v[:15].ljust(16))
            advanced.append(
                RadioSetting("openradioname." + field, label, value))

        work = RadioSettingGroup("workmode", "Work Mode Settings")
        _add_settings(work, "workmodesettings", mem.workmodesettings,
                      WORKMODE)
        for field, label in (("mrAch", "MR A Channel #"),
                             ("mrBch", "MR B Channel #")):
            number = int(getattr(mem.workmodesettings, field)) + 1
            work.append(RadioSetting(
                "workmodesettings." + field, label,
                RadioSettingValueInteger(
                    1, th_uv88.CHAN_NUM, min(number, th_uv88.CHAN_NUM))))

        return RadioSettings(basic, advanced, work, self._get_fm_settings())

    def _get_fm_settings(self):
        mem = self._memobj
        group = RadioSettingGroup("fmradioc", "FM Radio Settings")

        def apply_freq(setting, obj, field):
            setattr(obj, field, int(round(float(setting.value) * 100000)))

        def apply_preset(setting, index):
            mask = 1 << (index % 8)
            bits = int(mem.fmmap.fmset[index // 8]) & ~mask
            if bool(setting.value):
                bits |= mask
            mem.fmmap.fmset[index // 8] = bits

        def add_freq(name, label, obj, field, default):
            freq = int(getattr(obj, field)) / 100000.0
            if not 64.0 <= freq <= 108.0:
                freq = default
            setting = RadioSetting(
                name, label, RadioSettingValueFloat(64.0, 108.0, freq, 0.1, 1))
            setting.set_apply_callback(apply_freq, obj, field)
            group.append(setting)

        add_freq("fmfrqs.fmcur", "Manual FM Freq (MHz)",
                 mem.fmfrqs, "fmcur", 100.7)
        for i in range(24):
            station = mem.fm_stations[i]
            valid = 6400000 <= int(station.rxfreq) <= 10800000
            enabled = bool(int(mem.fmmap.fmset[i // 8]) & (1 << (i % 8)))
            setting = RadioSetting(
                "fmmap.fmset/%i" % i, "FM Preset %02i" % (i + 1),
                RadioSettingValueBoolean(valid and enabled))
            setting.set_apply_callback(apply_preset, i)
            group.append(setting)
            add_freq("fm_stations/%i.rxfreq" % i,
                     "    Preset %02i Freq" % (i + 1),
                     station, "rxfreq", 88.0)
        return group
