+++
title = "GetBattlegroundCumulativeNumEarnedMedalsById"
api_version = "101051"
category = "General"
+++

# GetBattlegroundCumulativeNumEarnedMedalsById

Returns the number of cumulative medals earned for a specific medal ID in battlegrounds.

## Signature

```lua
GetBattlegroundCumulativeNumEarnedMedalsById(*integer* _medalId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| medalId | integer | The ID of the medal to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| count | integer | The number of cumulative medals earned for the specified ID. |

## Example

```lua
local medalId = 1
local count = GetBattlegroundCumulativeNumEarnedMedalsById(medalId)
