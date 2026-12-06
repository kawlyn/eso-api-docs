+++
title = "HousingEditorRequestSelectedPlacement"
api_version = "101051"
category = "General"
+++

# HousingEditorRequestSelectedPlacement

Requests the placement of the currently selected item in the housing editor and returns the result of the request.

## Signature

```lua
HousingEditorRequestSelectedPlacement()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | HousingRequestResult | The result of the placement request. |

## Example

```lua
local result = HousingEditorRequestSelectedPlacement()
ZO_AlertEvent(EVENT_HOUSING_EDITOR_REQUEST_RESULT, result)
if result == HOUSING_REQUEST_RESULT_SUCCESS then
    PlaySound(SOUNDS.HOUSING_EDITOR_PLACE_ITEM)
end
