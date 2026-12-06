+++
title = "GetChapterEnumFromUpgradeId"
api_version = "101051"
category = "General"
+++

# GetChapterEnumFromUpgradeId

Converts a chapter upgrade ID to a Chapter enum value.

## Signature

```lua
GetChapterEnumFromUpgradeId(*integer* _chapterUpgradeId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| chapterUpgradeId | integer | The chapter upgrade ID to look up. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| chapterEnum | [Chapter|#Chapter] | The Chapter enum value corresponding to the upgrade ID. |

## Example

```lua
local chapterUpgradeId = 12345
local chapterEnum = GetChapterEnumFromUpgradeId(chapterUpgradeId)
