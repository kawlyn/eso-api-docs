+++
title = "HousingEditorToggleSelectedFurniturePathState"
api_version = "101051"
category = "General"
+++

# HousingEditorToggleSelectedFurniturePathState

Toggles the path state of the selected furniture in the housing editor and returns the result of the request.

## Signature

```lua
HousingEditorToggleSelectedFurniturePathState()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | HousingRequestResult | The result of the path state toggle request. |

## Example

```lua
local result = HousingEditorToggleSelectedFurniturePathState()
ZO_AlertEvent(EVENT_HOUSING_EDITOR_REQUEST_RESULT, result)
