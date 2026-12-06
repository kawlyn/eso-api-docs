+++
title = "GetNumCrownGemsFromItemManualGemification"
api_version = "101051"
category = "General"
+++

# GetNumCrownGemsFromItemManualGemification

Returns the number of items required and the number of Crown Gems awarded for manually gemifying an item in a specific bag and slot.

## Signature

```lua
GetNumCrownGemsFromItemManualGemification(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemsRequired | integer | The number of items required for the conversion. |
| gemsAwarded | integer | The number of Crown Gems awarded for the conversion. |

## Example

```lua
local itemsRequired, gemsAwarded = GetNumCrownGemsFromItemManualGemification(bagId, slotIndex)
if itemsRequired > 0 and gemsAwarded > 0 then
    slot.isGemmable = true
    slot.requiredPerGemConversion = itemsRequired
    slot.gemsAwardedPerConversion = gemsAwarded
end
