+++
title = "IsInHousingEditorPlacementMode"
api_version = "101051"
category = "General"
+++

# IsInHousingEditorPlacementMode

Checks whether the player is currently in the placement mode of the housing editor.

## Signature

```lua
IsInHousingEditorPlacementMode()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isPlacementMode | bool | True if the player is in placement mode, false otherwise. |

## Example

```lua
if IsInHousingEditorPlacementMode() then
    local hideRotate = false
    local hidePrecisionRotate = true
    local hidePrecisionMove = true
end
