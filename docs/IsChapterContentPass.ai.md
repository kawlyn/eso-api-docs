+++
title = "IsChapterContentPass"
api_version = "101051"
category = "General"
+++

# IsChapterContentPass

Checks if a specified chapter upgrade is a content pass.

## Signature

```lua
IsChapterContentPass(*integer* _chapterUpgradeId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| chapterUpgradeId | integer | The chapter upgrade ID to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isContentPass | bool | True if the chapter upgrade is a content pass, false otherwise. |

## Example

```lua
local isContentPass = IsChapterContentPass(chapterUpgradeId)
