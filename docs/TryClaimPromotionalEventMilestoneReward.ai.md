+++
title = "TryClaimPromotionalEventMilestoneReward"
api_version = "101051"
category = "General"
+++

# TryClaimPromotionalEventMilestoneReward

Attempts to claim a reward for a promotional event milestone based on the provided campaign key, milestone index, and optional choice ID.

## Signature

```lua
TryClaimPromotionalEventMilestoneReward(id64 campaignKey, luaindex milestoneIndex, integer:nilable choiceId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignKey | id64 | Identifies the campaign. |
| milestoneIndex | luaindex | Identifies the milestone index. |
| choiceId | integer:nilable | Identifies the reward choice. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
TryClaimPromotionalEventMilestoneReward(123456789, 1, 0)
