+++
title = "GetCompanionNumSlotsUnlockedForLevel"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetCompanionNumSlotsUnlockedForLevel

Returns the number of unlocked slots for a specific companion level.

## Signature

```lua
GetCompanionNumSlotsUnlockedForLevel(*integer* _companionLevel_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| companionLevel | integer | The level of the companion. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numSlots | integer | The number of unlocked slots. |

## Example

```lua
local currentNumSlots = GetCompanionNumSlotsUnlockedForLevel(currentLevel)
