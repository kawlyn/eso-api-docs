+++
title = "GetCurrentChapterUpgradeId"
api_version = "101051"
category = "General"
+++

# GetCurrentChapterUpgradeId

Returns the ID of the current chapter upgrade available to the player.

## Signature

```lua
GetCurrentChapterUpgradeId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| chapterUpgradeId | integer | The ID of the current chapter upgrade. |

## Example

```lua
local currentChapterId = GetCurrentChapterUpgradeId()
