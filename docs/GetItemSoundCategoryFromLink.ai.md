+++
title = "GetItemSoundCategoryFromLink"
api_version = "101051"
category = "General"
+++

# GetItemSoundCategoryFromLink

Retrieves the sound category integer associated with a given item link string.

## Signature

```lua
GetItemSoundCategoryFromLink(string link)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The item link string. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemSoundCategory | integer | The sound category associated with the item link. |

## Example

```lua
local soundCategory = GetItemSoundCategoryFromLink(link)
if soundCategory then
    PlayItemSound(soundCategory, ITEM_SOUND_ACTION_SLOT)
end
