+++
title = "SetMapToMapListIndex"
api_version = "101051"
category = "General"
+++

# SetMapToMapListIndex

Switches the active map to the map at the specified index in the map list.

## Signature

```lua
SetMapToMapListIndex(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the map in the map list to switch to. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| setMapResult | [SetMapResultCode|#SetMapResultCode] | The result of the map set operation. |

## Example

```lua
local result = SetMapToMapListIndex(g_cyrodiilMapIndex)

if result == SET_MAP_RESULT_FAILED then
    return
end
