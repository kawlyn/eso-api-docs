+++
title = "HousingEditorCycleTarget"
api_version = "101051"
category = "General"
+++

# HousingEditorCycleTarget

Cycles the target in the housing editor and returns the result of the action.

## Signature

```lua
HousingEditorCycleTarget()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | HousingRequestResult | The result of the housing editor cycle target action. |

## Example

```lua
local result = HousingEditorCycleTarget()
ZO_AlertEvent(EVENT_HOUSING_EDITOR_REQUEST_RESULT, result)
if result == HOUSING_REQUEST_RESULT_SUCCESS then
    PlaySound(SOUNDS.RADIAL_MENU_SELECTION)
end
