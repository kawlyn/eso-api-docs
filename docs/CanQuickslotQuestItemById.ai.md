+++
title = "CanQuickslotQuestItemById"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# CanQuickslotQuestItemById

Checks if a quest item with the specified ID can be added to a quickslot.

## Signature

```lua
CanQuickslotQuestItemById(*integer* _questItemId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| questItemId | integer | The ID of the quest item to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canQuickslot | bool | True if the quest item can be quickslotted, false otherwise. |

## Example

```lua
if CanQuickslotQuestItemById(questItemId) then
    -- Item can be quickslotted
end
