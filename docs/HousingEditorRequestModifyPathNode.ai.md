+++
title = "HousingEditorRequestModifyPathNode"
api_version = "101051"
category = "General"
+++

# HousingEditorRequestModifyPathNode

Requests modification of a specific path node for a furniture item in the housing editor.

## Signature

```lua
HousingEditorRequestModifyPathNode(id64 furnitureId, luaindex index, integer worldX, integer worldY, integer worldZ, number headingRadians, [HousingPathMovementSpeed|#HousingPathMovementSpeed] speed, integer reachDestinationDelayTime)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureId | id64 | The ID of the furniture item. |
| index | luaindex | The index of the path node. |
| worldX | integer | The X coordinate of the path node. |
| worldY | integer | The Y coordinate of the path node. |
| worldZ | integer | The Z coordinate of the path node. |
| headingRadians | number | The heading of the path node in radians. |
| speed | [HousingPathMovementSpeed|#HousingPathMovementSpeed] | The movement speed of the path node. |
| reachDestinationDelayTime | integer | The delay time before reaching the destination. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | [HousingRequestResult|#HousingRequestResult] | The result of the modification request. |

## Example

No examples found in call sites.
