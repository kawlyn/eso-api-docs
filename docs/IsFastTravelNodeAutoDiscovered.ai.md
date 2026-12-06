+++
title = "IsFastTravelNodeAutoDiscovered"
api_version = "101051"
category = "General"
+++

# IsFastTravelNodeAutoDiscovered

Checks whether a fast travel node is auto-discovered.

## Signature

```lua
IsFastTravelNodeAutoDiscovered(luaindex nodeIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| nodeIndex | luaindex | The index of the fast travel node. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isAutoDiscovered | bool | True if the node is auto-discovered, false otherwise. |

## Example

```lua
local nodeIndex = 1
if IsFastTravelNodeAutoDiscovered(nodeIndex) then
    print("Node is auto-discovered")
end
