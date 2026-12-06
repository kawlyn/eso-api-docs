+++
title = "HousingEditorGetTargetInfo"
api_version = "101051"
category = "General"
+++

# HousingEditorGetTargetInfo

Returns the ID of the furniture currently targeted in the housing editor and the index of its placement path.

## Signature

```lua
HousingEditorGetTargetInfo()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureId | id64 | The ID of the furniture item currently targeted in the housing editor. |
| pathIndex | luaindex:nilable | The index of the placement path for the targeted furniture. |

## Example

```lua
local targetFurnitureId = HousingEditorGetTargetInfo()
