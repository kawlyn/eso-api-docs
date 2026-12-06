+++
title = "HousingEditorEditTargettedFurniturePath"
api_version = "101051"
category = "General"
+++

# HousingEditorEditTargettedFurniturePath

Initiates the process to edit the path for the furniture currently targeted in the housing editor.

## Signature

```lua
HousingEditorEditTargettedFurniturePath()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | HousingRequestResult | The result of the path editing request. |

## Example

```lua
local result = HousingEditorEditTargettedFurniturePath()
if result == HOUSING_REQUEST_RESULT_SUCCESS then
    -- Handle success
end
