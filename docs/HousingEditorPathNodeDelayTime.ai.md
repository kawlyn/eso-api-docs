+++
title = "HousingEditorPathNodeDelayTime"
api_version = "101051"
category = "General"
+++

# HousingEditorPathNodeDelayTime

Returns the delay time in milliseconds for a specific path node of a furniture item.

## Signature

```lua
HousingEditorPathNodeDelayTime(id64 furnitureId, luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureId | id64 | The ID of the furniture item. |
| index | luaindex | The index of the path node. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timeMS | integer | The delay time in milliseconds. |

## Example

```lua
local delayMS = HousingEditorPathNodeDelayTime(furnitureId, nodeIndex)
