+++
title = "TryClaimPromotionalEventActivityReward"
api_version = "101051"
category = "General"
+++

# TryClaimPromotionalEventActivityReward

Attempts to claim a reward for a promotional event activity based on the provided campaign key, activity index, and choice ID.

## Signature

```lua
TryClaimPromotionalEventActivityReward(id64 campaignKey, luaindex activityIndex, integer:nilable choiceId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignKey | id64 | The campaign key identifying the promotional event. |
| activityIndex | luaindex | The index of the activity. |
| choiceId | integer:nilable | The ID of the reward choice to claim. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local campaignKey = 12345678901234567890
local activityIndex = 1
local choiceId = 0
TryClaimPromotionalEventActivityReward(campaignKey, activityIndex, choiceId)
