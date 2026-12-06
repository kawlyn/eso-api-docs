+++
title = "HousingEditorRequestRemoveSelectedFurniture"
api_version = "101051"
category = "General"
+++

# HousingEditorRequestRemoveSelectedFurniture

Requests the removal of the currently selected furniture item from the housing editor and returns the result of the request.

## Signature

```lua
HousingEditorRequestRemoveSelectedFurniture()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | [HousingRequestResult|#HousingRequestResult] | A value indicating the outcome of the removal request. |

## Example

```lua
local result = HousingEditorRequestRemoveSelectedFurniture()
ZO_AlertEvent(EVENT_HOUSING_EDITOR_REQUEST_RESULT, result)
if result == HOUSING_REQUEST_RESULT_SUCCESS then
    PlaySound(SOUNDS.HOUSING_EDITOR_RETRIEVE_ITEM)
end
