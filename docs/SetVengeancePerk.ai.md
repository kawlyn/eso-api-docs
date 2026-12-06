+++
title = "SetVengeancePerk"
api_version = "101051"
category = "General"
+++

# SetVengeancePerk

Sets the tooltip content for a vengeance perk on the specified tooltip control.

## Signature

```lua
SetVengeancePerk(luaindex perkIndex, [VengeancePerkSlotFlags|#VengeancePerkSlotFlags] vengeancePerkSlotFlag, [VengeanceActionResult|#VengeanceActionResult] actionResult, luaindex:nilable roleIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| perkIndex | luaindex | The index of the vengeance perk. |
| vengeancePerkSlotFlag | [VengeancePerkSlotFlags|#VengeancePerkSlotFlags] | The slot flag for the vengeance perk. |
| actionResult | [VengeanceActionResult|#VengeanceActionResult] | The result of the action, often used to determine if the perk is disabled. |
| roleIndex | luaindex:nilable | The index of the role, if applicable. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SkillTooltip:SetVengeancePerk(perkIndex, slotFlag, actionResult)
