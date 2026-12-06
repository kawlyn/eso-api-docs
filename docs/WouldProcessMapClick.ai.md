+++
title = "WouldProcessMapClick"
api_version = "101051"
category = "General"
+++

# WouldProcessMapClick

Determines whether a map click at the specified normalized coordinates should be processed and returns the resulting map index.

## Signature

```lua
WouldProcessMapClick(number normalizedClickX, number normalizedClickY)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| normalizedClickX | number | The normalized X coordinate of the click. |
| normalizedClickY | number | The normalized Y coordinate of the click. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| wouldProcess | bool | True if the map click should be processed, otherwise false. |
| resultingMapIndex | luaindex:nilable | The index of the map resulting from the click, or nil. |

## Example

```lua
local wouldProcess, mapIndex = WouldProcessMapClick(0.5, 0.5)
