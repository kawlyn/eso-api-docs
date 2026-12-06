+++
title = "FastTravelToNode"
api_version = "101051"
category = "General"
+++

# FastTravelToNode

Initiates a fast travel to a specific node using the provided index.

## Signature

```lua
FastTravelToNode(*luaindex* _nodeIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| nodeIndex | luaindex | The index of the node to travel to. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
if data.confirmedFastTravel then
    PlaySound(SOUNDS.MAP_WAYSHRINE_TELEPORT)
    FastTravelToNode(data.nodeIndex)
    SCENE_MANAGER:ShowBaseScene()
end
