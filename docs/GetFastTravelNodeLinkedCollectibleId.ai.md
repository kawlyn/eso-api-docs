+++
title = "GetFastTravelNodeLinkedCollectibleId"
api_version = "101051"
category = "Collectibles"
+++

# GetFastTravelNodeLinkedCollectibleId

Returns the collectible ID associated with a specific fast travel node.

## Signature

```lua
GetFastTravelNodeLinkedCollectibleId(*luaindex* _nodeIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| nodeIndex | luaindex | The index of the fast travel node. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The collectible ID associated with the fast travel node. |

## Example

```lua
local collectibleId = GetFastTravelNodeLinkedCollectibleId(self:GetFastTravelNodeIndex())
