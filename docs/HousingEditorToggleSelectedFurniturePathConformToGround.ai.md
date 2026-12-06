+++
title = "HousingEditorToggleSelectedFurniturePathConformToGround"
api_version = "101051"
category = "General"
+++

# HousingEditorToggleSelectedFurniturePathConformToGround

Toggles the path conform to ground setting for the selected furniture and returns a result indicating the success or failure of the operation.

## Signature

```lua
HousingEditorToggleSelectedFurniturePathConformToGround()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | [HousingRequestResult|#HousingRequestResult] | Indicates the success or failure of the toggle operation. |

## Example

```lua
local result = HousingEditorToggleSelectedFurniturePathConformToGround()
ZO_AlertEvent(EVENT_HOUSING_EDITOR_REQUEST_RESULT, result)
