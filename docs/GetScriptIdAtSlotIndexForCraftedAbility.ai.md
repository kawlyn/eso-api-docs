+++
title = "GetScriptIdAtSlotIndexForCraftedAbility"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetScriptIdAtSlotIndexForCraftedAbility

Retrieves the script definition ID for a specific script index within a crafted ability's scribing slot.

## Signature

```lua
GetScriptIdAtSlotIndexForCraftedAbility(integer craftedAbilityId, [ScribingSlot|#ScribingSlot] slotType, luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftedAbilityId | integer | The ID of the crafted ability. |
| slotType | [ScribingSlot|#ScribingSlot] | The scribing slot type. |
| index | luaindex | The index of the script within the slot. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| scriptDefId | integer | The definition ID of the script. |

## Example

```lua
local numScriptsInCurrentSlot = GetNumScriptsInSlotForCraftedAbility(craftedAbilityId, SCRIBING_SLOT_RUNE)
for i = 1, numScriptsInCurrentSlot do
    local scriptId = GetScriptIdAtSlotIndexForCraftedAbility(craftedAbilityId, SCRIBING_SLOT_RUNE, i)
    print(scriptId)
end
