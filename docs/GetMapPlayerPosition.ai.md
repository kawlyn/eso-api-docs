+++
title = "GetMapPlayerPosition"
api_version = "101051"
category = "General"
+++

# GetMapPlayerPosition

Returns the normalized X and Z coordinates, heading, and visibility flags for a specified unit tag on the map.

## Signature

```lua
GetMapPlayerPosition(*string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| normalizedX | number | The normalized X coordinate. |
| normalizedZ | number | The normalized Z coordinate. |
| heading | number | The heading of the unit. |
| isShownInCurrentMap | bool | True if the unit is shown in the current map. |
| isSymbolicLocation | bool | True if the location is symbolic. |

## Example

```lua
local xLoc, yLoc, _, isInCurrentMap, isSymbolicLocation = GetMapPlayerPosition(unitTag)
