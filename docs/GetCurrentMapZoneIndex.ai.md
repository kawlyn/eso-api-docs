+++
title = "GetCurrentMapZoneIndex"
api_version = "101051"
category = "General"
+++

# GetCurrentMapZoneIndex

Returns the index of the current map zone.

## Signature

```lua
function GetCurrentMapZoneIndex()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneIndex | luaindex | The index of the current map zone. |

## Example

```lua
local currentZoneIndex = GetCurrentMapZoneIndex()
return ZO_ExplorationUtils_GetZoneStoryZoneIdByZoneIndex(currentZoneIndex)
