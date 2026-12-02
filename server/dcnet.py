#!/usr/bin/env python3
#
# Copyright (C) 2026 flyinghead
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU Affero General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU Affero General Public License for more details.
#
# You should have received a copy of the GNU Affero General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.

def readConfig(confFile):
    config = {}
    try:
        with open(confFile) as myfile:
            for line in myfile:
                if line.strip().startswith(tuple(['#', ';'])):
                    continue
                name, var = line.partition("=")[::2]
                name = name.strip()
                var = var.strip()
                if name == "":
                    continue
                values = var.split(",")
                for i in range(0, len(values)):
                    values[i] = values[i].strip()
                config[name] = values
    except FileNotFoundError:
        print(f"File not found: {confFile}")
    return config
