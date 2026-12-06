+++
title = "IsChapterOwned"
api_version = "101051"
category = "General"
+++

# IsChapterOwned

Checks whether the player owns the specified chapter upgrade.

## Signature

```lua
IsChapterOwned(*integer* _chapterUpgradeId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| chapterUpgradeId | integer | The unique identifier of the chapter upgrade to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isChapterOwned | bool | `true` if the player owns the chapter, `false` otherwise. |

## Example

```lua
local chapterUpgradeId = GetCurrentChapterUpgradeId()
if IsChapterOwned(chapterUpgradeId) then
    -- Logic to handle owned chapter
end
