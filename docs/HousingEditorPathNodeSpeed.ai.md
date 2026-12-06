+++
title = "HousingEditorPathNodeSpeed"
api_version = "101051"
category = "General"
+++

# HousingEditorPathNodeSpeed

Retrieves the movement speed of a specific path node for a furniture item in the housing editor.

## Signature

```lua
HousingEditorPathNodeSpeed(*id64* _furnitureId_, *luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureId | id64 | The ID of the furniture item. |
| index | luaindex | The index of the path node. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| movementSpeed | [HousingPathMovementSpeed] | The movement speed of the path node. |

## Example

```lua
local speed = HousingEditorPathNodeSpeed(furnitureId, nodeIndex)
