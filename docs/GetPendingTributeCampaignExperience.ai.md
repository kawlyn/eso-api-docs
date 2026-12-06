+++
title = "GetPendingTributeCampaignExperience"
api_version = "101051"
category = "General"
+++

# GetPendingTributeCampaignExperience

Retrieves the pending tribute campaign experience points.

## Signature

```lua
GetPendingTributeCampaignExperience()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| pendingCampaignXP | integer | The pending tribute campaign experience points. |

## Example

```lua
local pendingXP = GetPendingTributeCampaignExperience()
print(pendingXP)
