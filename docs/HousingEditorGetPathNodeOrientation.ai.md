+++
title = "HousingEditorGetPathNodeOrientation"
api_version = "101051"
category = "General"
+++

# HousingEditorGetPathNodeOrientation

Retrieves the pitch, yaw, and roll rotation values (in radians) for a specific path node of a furniture item in the housing editor.

## Signature

```lua
HousingEditorGetPathNodeOrientation(*id64* _furnitureId_, *luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureId | id64 | The ID of the furniture item. |
| index | luaindex | The index of the path node. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| pitchRadians | number | The pitch rotation in radians. |
| yawRadians | number | The yaw rotation in radians. |
| rollRadians | number | The roll rotation in radians. |

## Example

```lua
local pitch, yaw, roll = HousingEditorGetPathNodeOrientation(furnitureId, nodeIndex)
