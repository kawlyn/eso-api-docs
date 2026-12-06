+++
title = "SetVengeancePerkId"
api_version = "101051"
category = "General"
+++

# SetVengeancePerkId

Sets the vengeance perk ID and slot flags on a tooltip to display information about a specific vengeance perk.

## Signature

```lua
SetVengeancePerkId(*integer* _perkDefId_, *[VengeancePerkSlotFlags|#VengeancePerkSlotFlags]* _vengeancePerkSlotFlag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| perkDefId | integer | The ID of the vengeance perk definition. |
| vengeancePerkSlotFlag | [VengeancePerkSlotFlags|#VengeancePerkSlotFlags] | The slot flags for the vengeance perk. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SkillTooltip:SetVengeancePerkId(rewardData.rewardId, self.rewardableEventData:GetSlotFlags())
