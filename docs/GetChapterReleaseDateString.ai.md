+++
title = "GetChapterReleaseDateString"
api_version = "101051"
category = "General"
+++

# GetChapterReleaseDateString

Returns the release date string for a specific chapter upgrade based on its ID.

## Signature

```lua
GetChapterReleaseDateString(*integer* _chapterUpgradeId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| chapterUpgradeId | integer | The unique identifier for the chapter upgrade. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| releaseDateString | string | The release date string for the chapter upgrade. |

## Example

```lua
local releaseDateString = GetChapterReleaseDateString(chapterUpgradeId)
