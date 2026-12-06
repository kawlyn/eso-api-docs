+++
title = "HousingEditorSelectTargetUnderReticle"
api_version = "101051"
category = "General"
+++

# HousingEditorSelectTargetUnderReticle

Selects the target object under the player's reticle and returns the result of the selection attempt.

## Signature

```lua
HousingEditorSelectTargetUnderReticle()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | HousingRequestResult | The result of the selection attempt. |

## Example

```lua
local result = HousingEditorSelectTargetUnderReticle()
ZO_AlertEvent(EVENT_HOUSING_EDITOR_REQUEST_RESULT, result)
if result == HOUSING_REQUEST_RESULT_SUCCESS then
    PlaySound(SOUNDS.HOUSING_EDITOR_PICKUP_ITEM)
end
