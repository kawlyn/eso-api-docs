+++
title = "GetChapterSummary"
api_version = "101051"
category = "General"
+++

# GetChapterSummary

Retrieves the summary text for a specific chapter upgrade.

## Signature

```lua
GetChapterSummary(*integer* _chapterUpgradeId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| chapterUpgradeId | integer | The chapter upgrade ID. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| chapterSummary | string | The summary text for the chapter upgrade. |

## Example

```lua
local summary = GetChapterSummary(12345)
