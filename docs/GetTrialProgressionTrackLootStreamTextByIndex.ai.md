+++
title = "GetTrialProgressionTrackLootStreamTextByIndex"
api_version = "101051"
category = "General"
+++

# GetTrialProgressionTrackLootStreamTextByIndex

Returns the loot stream text for a specific trial progression track index.

## Signature

```lua
GetTrialProgressionTrackLootStreamTextByIndex(*luaindex* _trackIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| trackIndex | luaindex | The index of the trial progression track. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| lootStreamName | string | The text name of the loot stream. |

## Example

```lua
local lootStreamText = GetTrialProgressionTrackLootStreamTextByIndex(1)
