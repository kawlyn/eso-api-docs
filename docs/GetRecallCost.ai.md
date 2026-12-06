+++
title = "GetRecallCost"
api_version = "101051"
category = "General"
+++

# GetRecallCost

Returns the cost to recall to the specified wayshrine node.

## Signature

```lua
GetRecallCost(luaindex nodeIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| nodeIndex | luaindex | The index of the wayshrine node. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| cost | integer | The cost to recall to the specified wayshrine node. |

## Example

```lua
local cost = GetRecallCost(nodeIndex)
