+++
title = "GetChapterOverrideDisplayName"
api_version = "101051"
category = "General"
+++

# GetChapterOverrideDisplayName

Retrieves a custom display name for a chapter upgrade, overriding the default name if one exists.

## Signature

```lua
GetChapterOverrideDisplayName(*integer* _chapterUpgradeId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| chapterUpgradeId | integer | The unique identifier for the chapter upgrade. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| overrideDisplayName | string | The custom display name for the chapter upgrade, or an empty string if no override exists. |

## Example

```lua
local overrideName = GetChapterOverrideDisplayName(chapterUpgradeId)
if overrideName ~= "" then
    self.name = overrideName
end
