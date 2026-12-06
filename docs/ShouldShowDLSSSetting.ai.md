+++
title = "ShouldShowDLSSSetting"
api_version = "101051"
category = "General"
+++

# ShouldShowDLSSSetting

Determines whether DLSS (Deep Learning Super Sampling) is a valid option for the Anti-Aliasing setting.

## Signature

```lua
ShouldShowDLSSSetting()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| shouldShowDLSSSetting | bool | Returns `true` if DLSS is available, otherwise returns `false`. |

## Example

```lua
local validOptions = ShouldShowDLSSSetting() and { ANTIALIASING_TYPE_DLSS } or { ANTIALIASING_TYPE_NONE, ANTIALIASING_TYPE_FXAA, ANTIALIASING_TYPE_TAA }
