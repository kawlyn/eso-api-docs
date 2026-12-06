+++
title = "GetItemSoundCategory"
api_version = "101051"
category = "General"
+++

# GetItemSoundCategory

Returns the sound category integer for the item at the specified bag and slot index.

## Signature

```lua
GetItemSoundCategory(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemSoundCategory | integer | The sound category integer for the item. |

## Example

```lua
local soundCategory = GetItemSoundCategory(sourceBag, sourceSlot)
PlayItemSound(soundCategory, ITEM_SOUND_ACTION_PICKUP)
