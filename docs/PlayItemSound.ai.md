+++
title = "PlayItemSound"
api_version = "101051"
category = "General"
+++

# PlayItemSound

Plays a sound effect for an item based on its category and the action being performed.

## Signature

```lua
PlayItemSound(*[ItemUISoundCategory|#ItemUISoundCategory]* _itemSoundCategory_, *[ItemUISoundAction|#ItemUISoundAction]* _itemSoundAction_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemSoundCategory | ItemUISoundCategory | The category of the item (e.g., quest item, normal item). |
| itemSoundAction | ItemUISoundAction | The action being performed (e.g., acquire, unequip, slot). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local soundCategory = GetItemSoundCategoryFromLink(link)
if soundCategory then
    PlayItemSound(soundCategory, ITEM_SOUND_ACTION_SLOT)
end
