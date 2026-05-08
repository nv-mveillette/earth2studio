# SPDX-FileCopyrightText: Copyright (c) 2024-2026 NVIDIA CORPORATION & AFFILIATES.
# SPDX-FileCopyrightText: All rights reserved.
# SPDX-License-Identifier: Apache-2.0
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
# http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import warnings

# PrognosticModel base class is always available without optional deps
from earth2studio.models.px.base import PrognosticModel

# Mapping of public name -> (module path, class name).
# Modules are imported on first attribute access rather than at package load
# time, so that importing a single model (e.g. FCN3) does not trigger the
# transitive dependencies of unrelated models (e.g. StormCast's zarr/xarray
# or ACE2's cftime).
_LAZY_IMPORTS: dict[str, tuple[str, str]] = {
    "ACE2ERA5":           ("earth2studio.models.px.ace2",                  "ACE2ERA5"),
    "AIFS":               ("earth2studio.models.px.aifs",                  "AIFS"),
    "AIFSENS":            ("earth2studio.models.px.aifsens",               "AIFSENS"),
    "Atlas":              ("earth2studio.models.px.atlas",                  "Atlas"),
    "Aurora":             ("earth2studio.models.px.aurora",                "Aurora"),
    "CBottleVideo":       ("earth2studio.models.px.cbottle_video",         "CBottleVideo"),
    "DLESyM":             ("earth2studio.models.px.dlesym",                "DLESyM"),
    "DLESyMLatLon":       ("earth2studio.models.px.dlesym",                "DLESyMLatLon"),
    "DLWP":               ("earth2studio.models.px.dlwp",                  "DLWP"),
    "DiagnosticWrapper":  ("earth2studio.models.px.dxwrapper",             "DiagnosticWrapper"),
    "FCN":                ("earth2studio.models.px.fcn",                   "FCN"),
    "FCN3":               ("earth2studio.models.px.fcn3",                  "FCN3"),
    "FengWu":             ("earth2studio.models.px.fengwu",                "FengWu"),
    "FuXi":               ("earth2studio.models.px.fuxi",                  "FuXi"),
    "GenCastMini":        ("earth2studio.models.px.gencast_mini",          "GenCastMini"),
    "GraphCastOperational": ("earth2studio.models.px.graphcast_operational", "GraphCastOperational"),
    "GraphCastSmall":     ("earth2studio.models.px.graphcast_small",       "GraphCastSmall"),
    "InterpModAFNO":      ("earth2studio.models.px.interpmodafno",         "InterpModAFNO"),
    "Pangu3":             ("earth2studio.models.px.pangu",                 "Pangu3"),
    "Pangu6":             ("earth2studio.models.px.pangu",                 "Pangu6"),
    "Pangu24":            ("earth2studio.models.px.pangu",                 "Pangu24"),
    "Persistence":        ("earth2studio.models.px.persistence",           "Persistence"),
    "SFNO":               ("earth2studio.models.px.sfno",                  "SFNO"),
    "StormCast":          ("earth2studio.models.px.stormcast",             "StormCast"),
    "StormScopeGOES":     ("earth2studio.models.px.stormscope",            "StormScopeGOES"),
    "StormScopeMRMS":     ("earth2studio.models.px.stormscope",            "StormScopeMRMS"),
}

# Silence warning spam from various models
warnings.filterwarnings("ignore")
warnings.filterwarnings("ignore", category=FutureWarning)


def __getattr__(name: str) -> object:
    if name in _LAZY_IMPORTS:
        import importlib

        module_path, class_name = _LAZY_IMPORTS[name]
        mod = importlib.import_module(module_path)
        return getattr(mod, class_name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


def __dir__() -> list[str]:
    return ["PrognosticModel", *_LAZY_IMPORTS.keys()]
