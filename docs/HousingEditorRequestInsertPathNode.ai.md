+++
title = "HousingEditorRequestInsertPathNode"
api_version = "101051"
category = "General"
+++

# HousingEditorRequestInsertPathNode

Requests to insert a new path node into a furniture path at a specific index.

## Signature

```lua
HousingEditorRequestInsertPathNode(id64 furnitureId, luaindex index, integer worldX, integer worldY, integer worldZ, number headingRadians, [HousingPathMovementSpeed|#HousingPathMovementSpeed] speed, integer reachDestinationDelayTime)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureId | id64 | The ID of the furniture item. |
| index | luaindex | The index where the new node will be inserted. |
| worldX | integer | The X coordinate of the node. |
| worldY | integer | The Y coordinate of the node. |
| worldZ | integer | The Z coordinate of the node. |
| headingRadians | number | The heading of the node. |
| speed | [HousingPathMovementSpeed|#HousingPathMovementSpeed] | The movement speed of the path. |
| reachDestinationDelayTime | integer | The delay time before reaching the destination. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | [HousingRequestResult|#HousingRequestResult] | The result of the request. |

## Example

No examples found in call sites.
