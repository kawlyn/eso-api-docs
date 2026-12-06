+++
title = "TryClaimPromotionalEventCapstoneReward"
api_version = "101051"
category = "General"
+++

# TryClaimPromotionalEventCapstoneReward

Attempts to claim the promotional event capstone reward for a specific campaign and choice.

## Signature

```lua
TryClaimPromotionalEventCapstoneReward(id64 campaignKey, integer:nilable choiceId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignKey | id64 | The key of the promotional event campaign. |
| choiceId | integer:nilable | The ID of the reward choice to claim. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local campaignKey = 12345678901234567890
local choiceId = 1
TryClaimPromotionalEventCapstoneReward(campaignKey, choiceId)
