+++
title = "IsValidEmoteForSlot"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# IsValidEmoteForSlot

Checks if the specified emote ID is valid for the given action slot and hotbar category.

## Signature

```lua
IsValidEmoteForSlot(*integer* _emoteId_, *luaindex* _actionSlotIndex_, *[HotBarCategory|#HotBarCategory]* _hotbarCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| emoteId | integer | The ID of the emote to check. |
| actionSlotIndex | luaindex | The index of the action slot. |
| hotbarCategory | [HotBarCategory|#HotBarCategory] | The category of the hotbar. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| valid | bool | True if the emote is valid for the slot and category, otherwise false. |

## Example

```lua
local validInSlot = IsValidEmoteForSlot(emoteId, slotNum, hotbarCategory)
if validInSlot then
    print("Emote is valid for this slot.")
end
