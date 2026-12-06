+++
title = "HousingEditorBeginLinkingTargettedFurniture"
api_version = "101051"
category = "General"
+++

# HousingEditorBeginLinkingTargettedFurniture

Initiates the process to link a piece of furniture that is currently targeted in the housing editor.

## Signature

```lua
HousingEditorBeginLinkingTargettedFurniture()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
|  |  | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | HousingRequestResult | The result of the furniture linking request. |

## Example

```lua
local result = HousingEditorBeginLinkingTargettedFurniture()
ZO_AlertEvent(EVENT_HOUSING_EDITOR_REQUEST_RESULT, result)
if result == HOUSING_REQUEST_RESULT_SUCCESS then
    PlaySound(SOUNDS.HOUSING_EDITOR_PICKUP_ITEM)
end
