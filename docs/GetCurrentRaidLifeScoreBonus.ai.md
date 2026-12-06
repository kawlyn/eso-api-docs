+++
title = "GetCurrentRaidLifeScoreBonus"
api_version = "101051"
category = "General"
+++

# GetCurrentRaidLifeScoreBonus

Retrieves the current life score bonus for the active raid.

## Signature

```lua
GetCurrentRaidLifeScoreBonus()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currentLifeScoreBonus | integer:nilable | The current life score bonus for the raid. |

## Example

```lua
local vitalityBonus = GetCurrentRaidLifeScoreBonus()
