+++
title = "GetChapterCollectibleId"
api_version = "101051"
category = "Collectibles"
+++

# GetChapterCollectibleId

Returns the collectible ID associated with the specified chapter upgrade ID.

## Signature

```lua
GetChapterCollectibleId(*integer* _chapterUpgradeId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| chapterUpgradeId | integer | The ID of the chapter upgrade. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible for the chapter upgrade. |

## Example

```lua
local chapterUpgradeId = GetCurrentChapterUpgradeId()
local chapterCollectibleId = GetChapterCollectibleId(chapterUpgradeId)
ZO_CharacterSelectChapterUpgradeTitle:SetText(zo_strformat(SI_CHARACTER_SELECT_CHAPTER_LOCKED_FORMAT, GetCollectibleName(chapterCollectibleId)))
