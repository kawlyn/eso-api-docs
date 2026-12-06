+++
title = "GetNumScriptsInSlotForCraftedAbility"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetNumScriptsInSlotForCraftedAbility

Returns the number of scribing scripts currently assigned to a specific slot for a crafted ability.

## Signature

```lua
GetNumScriptsInSlotForCraftedAbility(integer craftedAbilityId, ScribingSlot slotType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftedAbilityId | integer | The ID of the crafted ability. |
| slotType | ScribingSlot | The type of scribing slot to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numScripts | integer | The number of scripts in the specified slot. |

## Example

```lua
local numScriptsInCurrentSlot = GetNumScriptsInSlotForCraftedAbility(craftedAbilityId, scribingSlot)
for i = 1, numScriptsInCurrentSlot do
    local scriptId = GetScriptIdAtSlotIndexForCraftedAbility(craftedAbilityId, scribingSlot, i)
end
