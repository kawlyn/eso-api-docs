+++
title = "IsValidQuickChatForSlot"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# IsValidQuickChatForSlot

Checks if a quick chat ID is valid for a specific action slot and hotbar category.

## Signature

```lua
IsValidQuickChatForSlot(*integer* _quickChatId_, *luaindex* _actionSlotIndex_, *[HotBarCategory|#HotBarCategory]* _hotbarCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| quickChatId | integer | The ID of the quick chat to check. |
| actionSlotIndex | luaindex | The index of the action slot to check. |
| hotbarCategory | [HotBarCategory|#HotBarCategory] | The category of the hotbar to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| valid | bool | True if the quick chat is valid for the slot and category, false otherwise. |

## Example

```lua
local function HandleQuickChatSlotPickup(quickChatId)
    local hotbarCategory = self:GetHotbarCategory()
    for slotNum, slot in pairs(self.slots) do
        local validInSlot = IsValidQuickChatForSlot(quickChatId, slotNum, hotbarCategory)
        if validInSlot then
            self:ShowSlotDropCallout(slot:GetNamedChild("DropCallout"), true)
        end
    end
end
