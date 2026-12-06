+++
title = "GetMapPing"
api_version = "101051"
category = "General"
+++

# GetMapPing

Returns the normalized X and Y coordinates of a map ping for a specific unit tag.

## Signature

```lua
GetMapPing(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag of the player or group member. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| normalizedX | number | The normalized X coordinate of the ping. |
| normalizedY | number | The normalized Y coordinate of the ping. |

## Example

```lua
local x, y = GetMapPing(unitTag)
