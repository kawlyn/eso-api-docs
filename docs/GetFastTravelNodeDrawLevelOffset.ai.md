+++
title = "GetFastTravelNodeDrawLevelOffset"
api_version = "101051"
category = "General"
+++

# GetFastTravelNodeDrawLevelOffset

Returns the draw level offset for a fast travel node based on the provided index.

## Signature

```lua
GetFastTravelNodeDrawLevelOffset(nodeIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| nodeIndex | luaindex | The index of the fast travel node. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| drawLevelOffset | integer | The draw level offset for the node. |

## Example

```lua
local offset = GetFastTravelNodeDrawLevelOffset(nodeIndex)
