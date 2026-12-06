+++
title = "HousingEditorCanSelectTargettedFurniture"
api_version = "101051"
category = "General"
+++

# HousingEditorCanSelectTargettedFurniture

Checks if a targetted furniture item is available for selection in the housing editor.

## Signature

```lua
HousingEditorCanSelectTargettedFurniture()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasTarget | bool | True if a valid target exists, false otherwise. |

## Example

```lua
local canSelect = HousingEditorCanSelectTargettedFurniture()
if canSelect then
    -- Logic to select the targetted furniture
end
