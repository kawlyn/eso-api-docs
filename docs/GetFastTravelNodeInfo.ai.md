+++
title = "GetFastTravelNodeInfo"
api_version = "101051"
category = "General"
+++

# GetFastTravelNodeInfo

Retrieves information about a specific fast travel node, including its name, icon, type, and coordinates.

## Signature

```lua
GetFastTravelNodeInfo(*luaindex* _nodeIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| nodeIndex | luaindex | The index of the fast travel node. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| known | bool | True if the player knows this node. |
| name | string | The localized name of the node. |
| normalizedX | number | The normalized X coordinate of the node. |
| normalizedY | number | The normalized Y coordinate of the node. |
| icon | textureName | The texture name for the node icon. |
| glowIcon | textureName:nilable | The texture name for the node glow icon, if applicable. |
| poiType | [PointOfInterestType|#PointOfInterestType] | The type of point of interest for the node. |
| isShownInCurrentMap | bool | True if the node is shown in the current map. |
| linkedCollectibleIsLocked | bool | True if the linked collectible for this node is locked. |

## Example

```lua
local nodeIndex = 1
local known, name, _, _, icon, _, poiType = GetFastTravelNodeInfo(nodeIndex)
