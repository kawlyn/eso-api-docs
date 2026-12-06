+++
title = "GetPlayerRaidOfTheWeekProgressInfo"
api_version = "101051"
category = "General"
+++

# GetPlayerRaidOfTheWeekProgressInfo

Returns whether the player has started and completed the current raid of the week for a specific category.

## Signature

```lua
GetPlayerRaidOfTheWeekProgressInfo(*[RaidCategory|#RaidCategory]* _raidCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| raidCategory | [RaidCategory|#RaidCategory] | The raid category to check progress for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| inProgress | bool | True if the player has started the raid of the week. |
| complete | bool | True if the player has completed the raid of the week. |

## Example

```lua
local inProgress, complete = GetPlayerRaidOfTheWeekProgressInfo(raidCategory)
