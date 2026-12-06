+++
title = "IsChapterPreRelease"
api_version = "101051"
category = "General"
+++

# IsChapterPreRelease

Returns true if the specified chapter upgrade is currently in a pre-release state.

## Signature

```lua
IsChapterPreRelease(chapterUpgradeId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| chapterUpgradeId | integer | The ID of the chapter upgrade to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isPreRelease | bool | True if the chapter upgrade is in a pre-release state, false otherwise. |

## Example

```lua
local isPreRelease = IsChapterPreRelease(12345)
if isPreRelease then
    print("Chapter is in pre-release")
end
