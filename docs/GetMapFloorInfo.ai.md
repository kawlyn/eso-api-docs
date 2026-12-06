+++
title = "GetMapFloorInfo"
api_version = "101051"
category = "General"
+++

# GetMapFloorInfo

Returns the current floor index and the total number of floors for the current map.

## Signature

```lua
GetMapFloorInfo()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currentFloor | luaindex | The current floor index. |
| numFloors | integer | The total number of floors. |

## Example

```lua
local currentFloor, numFloors = GetMapFloorInfo()
