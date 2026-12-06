+++
title = "GetSpectatableUnitName"
api_version = "101051"
category = "General"
+++

# GetSpectatableUnitName

Returns the name of the spectatable unit at the specified index.

## Signature

```lua
GetSpectatableUnitName(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the spectatable unit. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the unit. |

## Example

```lua
local currentSpectatorIndex = GetSpectatorCameraTargetIndex()
local unitName = GetSpectatableUnitName(currentSpectatorIndex)
print(unitName)
